# 单份普通开迹的混合触面界与相应削弱

取[单份根闭迹触面界](probe-root.md#反射图)的有限反射图，左内区 $L$，镜面 $S$，右半为 $\theta L$，$G_{ij}=\langle z_i\bar z_j\rangle$。用普通有向流，在每点对出入半边及外标签作均匀配对。对 $i,j\in L$，以 $P_{ij}(S)$ 记从 $i$ 到 $j$ 的指定开迹触面质量，分母为真空配分。总质量为 $G_{ij}$。同址时就是单份根闭迹的触面概率。以下为研究推导。

## 混合界

有
$$
 \boxed{\quad
 P_{ij}(S)
   \ \le\ \min\left\{
       G_{i,\theta j},
       \ \langle z_i z_j\bar z_{\theta i}\bar z_{\theta j}\rangle^{1/2}
                   \right\}.
 \quad}                                                                 \tag{1}
$$
更一般地，对非负 $f,g$ 支在 $L$，置 $Z_f=\sum_i f_i z_i$，$G_{fg}=\langle Z_f\bar Z_g\rangle$，
$P_{fg}=\sum_{ij} f_i g_j P_{ij}$，则
$$
 P_{fg}(S)\le\min\left\{
   G_{f,\theta g},
   \ \langle Z_f Z_g\bar Z_{\theta f}\bar Z_{\theta g}\rangle^{1/2}
                    \right\}.                                           \tag{2}
$$

证明条件于镜面角，记左半条件期望为 $\mu$，$m_f=\mu(Z_f)$，
$U_{fg}=\sum_{ij}f_i g_j U_{ij}$，其中 $U$ 如[任意平面场下的协方差界 (3)](probe-root.md#任意有限铁磁-xy-图)。由该界逐对相加，
$$
 |\operatorname{Cov}_\mu(Z_f,\bar Z_g)|
       +|\operatorname{Cov}_\mu(Z_f,Z_g)|\le U_{fg}.
$$
这里复协方差按双线性定义。确实，以两组实平面方向作投影，实协方差是上述两个复数分别乘 $e^{\mathrm i(t-u)}$ 和 $e^{\mathrm i(t+u)}$ 后的实部和的一半。可独立选择两个相位使两项同时为模。由此
$$
 \begin{aligned}
 \operatorname{Re}\mu(Z_f\bar Z_g)-U_{fg}
   &\le \operatorname{Re}(m_f\bar m_g)
                   -|\mu(Z_f Z_g)-m_fm_g|\\
   &\le |\mu(Z_f Z_g)|.
 \end{aligned}
$$
按镜面边缘律取期望。左侧等于 $P_{fg}(S)$，即保留两外腿在左半直接相连的配对得 $\mathbb E_S U_{fg}$，其余的必触面。实向量的指定配对与普通有向配对给同一无向律，理由与[同址情形](disc.md#条件于镜面)相同。由条件独立，
$\mathbb E_S\operatorname{Re}(m_f\bar m_g)=G_{f,\theta g}$，
$\mathbb E_S|\mu(Z_f Z_g)|^2=\langle Z_f Z_g\bar Z_{\theta f}\bar Z_{\theta g}\rangle$，所以得到 (2)。特别还保留了差式
$$
 \mathbb E_S|\mu(Z_f Z_g)-m_f m_g|\le G_{f,\theta g}-P_{fg}(S).
                                                                         \tag{3}
$$

## 披露后的精确读数

在同一图的真空律中披露全部触及 $S$ 的普通闭迹。存在同一个随机向量 $t\in[0,1]^L$，置 $J_t(u,v)=\sqrt{t_ut_v}J_{uv}$ 于 $L$ 内，并写 $G_{J_t}$ 为该削弱图上的零场自由二点，则
$$
 \boxed{\quad \mathbb E\sqrt{t_it_j}\,G_{J_t}(i,j)=G_{ij}-P_{ij}(S),\qquad
    \mathbb E(1-t_i)=P_{ii}(S)\le \sqrt{K_{i,\theta i}} .\quad}             \tag{4}
$$
$K_{ab}=\langle z_a^2\bar z_b^2\rangle$。这里用普通配对，没有作[两侧合并以后的反向配对](../../sector/fold.md#有限图的折叠参数)。

具体地，内点 $v$ 已披露 $l_v$ 个接合，未披露部分有 $m_v$ 个接合。若 $l_v=0$ 取 $t_v=1$，否则用
$$
  \frac1{(l_v+m_v)!}
      =\frac1{m_v!}\int_0^1 t_v^{m_v}
                  \frac{(1-t_v)^{l_v-1}}{(l_v-1)!}\,dt_v .
$$
剩下的每个半边和外腿带 $\sqrt{t_v}$，面上不再留有未披露的半边。每条披露闭迹原本就满足定向守恒，不引入剩余源。边副本的选择数使披露与未披露部分的边阶乘分离，保留闭迹的重数。因此给定披露记录及所有 $t$，两半余图独立，按各自的削弱零场自由律计算。用同样的披露过程处理外腿在左内区直接接成开迹的项，所余外腿仅贡献 $\sqrt{t_i t_j}G_{J_t}(i,j)$。由真空记录的边缘律得 (4) 第一式。取 $i=j$ 并使用 (1) 得第二式。

记 $G_L$ 为未削弱的自由左半二点。由铁磁单调性还有
$$
 0\le G_{ij}-G_L(i,j)\le P_{ij}(S)\le G_{i,\theta j},\qquad
 \mathbb E\sqrt{t_it_j}\,G_{J_t}(i,j)\ge G_{ij}-G_{i,\theta j}.
$$
最后这个不等号的方向与[反向配对下的削弱 (2)](../../sector/fold.md#有限图的折叠参数)相反。因而即使 (4) 的同点亏损更小，也不能在折叠反射求和中把两个参数场直接互换。
