# 没有共同空轴时逐条游走比较两份实场

取有限图、固定整数 $N\ge 1$，单位球面乘积先验，$N=1$ 取均匀符号。作用为

$$
       \sum_{i<j}s_i^{\mathsf T}L_{ij}s_j
       -\sum_i s_i^{\mathsf T}B_i s_i+\sum_i H_i\cdot s_i,
       \qquad \|L_{ij}\|_{\mathrm{op}}\le J_{ij},\qquad B_i\succeq 0 .
$$

$L_{ji}=L_{ij}^{\mathsf T}$，$J$ 对称，边矩阵对角块为零。保持 $L,B,J$ 不变，允许两份场 $H,H'$ 取遍整个 $\mathbb R^N$，各点可以不同。记配分为 $Z_H$，均值为 $m_i(H)$。以下为研究证明，待复核。

## 两份场共用同一条游走

对于有限游走 $\gamma=(x_0=i,\ldots,x_l=j)$，记 $v_x$ 为顶点表中 $x$ 出现的次数，包括起终点，允许零步。令 $Z_H^{[v]}$ 把每点先验换成 $N+2v_x$ 维的单位球面概率，作用仍只用前 $N$ 个坐标。定义

$$
   w_H(\gamma)=
       \left(\prod_{k=1}^l J_{x_{k-1}x_k}\right)
       \left(\prod_x\prod_{q=0}^{v_x-1}\frac1{N+2q}\right)
                         \frac{Z_H^{[v]}}{Z_H}.
$$

这是非负数，$H$ 无需有任何符号限制。记
$K_H^\circ(i,j)=\sum_{\gamma:i\to j}w_H(\gamma)$，即[实场的标记核](../../continuity/real-wick.md#被标记的一条路)。的确依次抽去路边的有编号副本，其选择数消去相应阶乘，经过 $x$ 时用去 $v_x$ 对，再对余图按升维先验配对，恰得到所列球面分母。级数绝对收敛，有限图上配分比有与 $v$ 无关的上界，分母含有 $\prod_x v_x!$。

有如下估计。式 (5) 还可在同一条格路上分辨削弱参数。

$$
 \boxed{\begin{aligned}
      |m_i(H')-m_i(H)|
      &\le \sum_j |H'_j-H_j|\sum_{\gamma:i\to j}
                                  \sqrt{w_H(\gamma)w_{H'}(\gamma)}\\
      &\le \sum_j |H'_j-H_j|\sqrt{K_H^\circ(i,j)K_{H'}^\circ(i,j)} .
 \end{aligned}}                                                     \tag{1}
$$

第二行是 Cauchy。若有共同空轴且沿该轴的边强恰为 $J$、单点矩阵在该轴为零，则两个核都是真实自旋二点，包含[余维一比较](axis.md#两份实场)。一般情形下不能在 (1) 中直接把 $K_H^\circ$ 换成有界自旋的二点。

## 先比较高斯槽

用[张量 Wick 估计](../../dimer-hit/color-wick.md)中实高斯的情形。槽集记为 $I$，有独立标准实 $N$ 维高斯 $g_k$ 及实矩阵 $D_{ak}$，$\|D_{ak}\|_{\mathrm{op}}\le A_{ak}$，置 $C=AA^{\mathsf T}$，

$$
       F_S(b)=\mathbb E\prod_{a\in I\setminus S}
          \left|b_a+2^{-1/2}\sum_k D_{ak}g_k\right|^2,\qquad
       F(b)=F_\varnothing(b).
$$

对两表 $b,c$ 假定 $F(b)F(c)>0$。对任意实方向表 $u$，有

$$
 \boxed{\quad
  \frac12|\partial_u\log F(b)-\partial_u\log F(c)|
     \le \sum_{a,d}|u_a|\,|b_d-c_d|
       \sum_{\sigma:a\to d} C_\sigma
       \sqrt{\frac{F_{V(\sigma)}(b)}{F(b)}
             \frac{F_{V(\sigma)}(c)}{F(c)}} .
 \quad}                                                             \tag{2}
$$

$\sigma$ 在槽图上不重复顶点，$C_\sigma$ 为边权积。$a=d$ 时只取长度零。

**等范数。** 记 $p_{b,S}$ 为在未删槽上取
$b_a+2^{-1/2}\sum_k D_{ak}\zeta_k$
的张量积，$\zeta_k$ 为标准圆复高斯向量。令 $\mathcal W$ 为[实高斯转换](../../continuity/real-wick.md#一个相位)中的微分算子，指数是对全部复坐标的二次微分之和乘 $1/2$。则
$\mathbb E\|\mathcal W p_{b,S}\|^2=F_S(b)$。
令 $A_b=\mathcal W p_{b,\varnothing}/\sqrt{F(b)}$，$A_c$ 同定义。将[自适应随机泛函 (4)](../../dimer-hit/color-wick.md#保持实内积的随机泛函)用在

$$
                          f=A_b+A_c,\qquad g=A_b-A_c .
$$

它们的实内积期望为零。由此得到**同一**随机泛函 $\lambda$，记

$$
    P_S=\frac{\lambda(\mathcal W p_{b,S})}{\sqrt{F(b)}},\qquad
    Q_S=\frac{\lambda(\mathcal W p_{c,S})}{\sqrt{F(c)}} .
$$

略去空下标写 $P,Q$。逐样本 $\|P\|=\|Q\|$，而
$\mathbb E\|P_S\|^2=F_S(b)/F(b)$，$Q_S$ 同理。令 $U,V$ 是 $P,Q$ 在分子上沿 $u$ 微分的结果，分母和抽到的泛函固定。由保持二阶矩及极化，(2) 左边是
$|\mathbb E\operatorname{Re}(\langle P,U\rangle-\langle Q,V\rangle)|$。

对 $P+Q,P-Q$ 应用[逐槽交换不变的双线性型 (7)](../../dimer-hit/color-wick.md#逐槽交换不变的双线性型)。得到逐样本的复双线性收缩 $\mathcal B$，满足

$$
     \mathcal B(Q,U)-\mathcal B(P,V)
                        =\langle P,U\rangle-\langle Q,V\rangle .
                                                                    \tag{3}
$$

这一步只用两个归一化张量的等范数，泛函不需同时保持两个范数各自的初值。

**沿交替路交换。** 固定 $u_a$。按[双匹配展开](../../dimer-hit/color-wick.md#两份张量匹配)，$P,Q$ 的每条匹配边 $xy$ 使用同一个两槽张量，Hilbert–Schmidt 范数至多 $C_{xy}$。两个未配向量分别是 $b_x$ 和 $c_x$ 加同一个随机向量。$U,V$ 要求相应匹配在 $a$ 处不接边，并用 $u_a$ 取代未配向量。

在 $\mathcal B(Q,U)$ 中，从 $a$ 起沿另一份匹配的边交替追踪，直到不能再走，得不重复槽路 $\sigma:a\to d$。若两份都在 $a$ 不接边则 $d=a$。把路上匹配与起点标记的两种归属交换，路外不动。用双线性型的对称性把两项都按 $b,c$ 顺序排列，这给出 $\mathcal B(P,V)$ 中对应的项。反向同样恢复。交换前后各槽上的两个输入可调换，因而路内只差在另一端的未配向量，取差就是 $\pm(b_d-c_d)$。长度零时在同一槽对 $u_a$ 和两份未配向量用相同对称性。

固定路后先把路外的所有匹配求和，得到 $P_{V(\sigma)},Q_{V(\sigma)}$。两项的归一化因子之积相同。由双线性型的范数界，路贡献至多

$$
             |u_a|\,|b_d-c_d|\, C_\sigma
                        \|P_{V(\sigma)}\|\,\|Q_{V(\sigma)}\| .
$$

最后取期望并用 Cauchy 即得 (2)。逐样本估计不含双线性型，故不涉及它的可测选择。

## 保留格边次序的球面极限

先将各点换成 $x_i=R_i s_i$，$R_i^2$ 独立，服从形状 $m+N/2$、率 $m$ 的 Gamma 分布，$m$ 为充分大整数。沿用[实高斯回到球面](../../continuity/real-wick.md#由实高斯回到球面)的分解，写

$$
    G=(\operatorname{diag}(m I+B_i)-L/2)^{-1},\quad
    C=(m I-J/2)^{-1},\qquad G=D D^{\mathsf T},\quad C=A A^{\mathsf T}.
$$

可取 $A$ 逐项非负且 $\|D_{ik}\|_{\mathrm{op}}\le A_{ik}$。以每点 $m$ 个槽重复两张矩阵的对应块行，槽 $a$ 所在点记为 $\pi(a)$。随机半径配分为

$$
               Z_{m,H}=c_m e^{H^{\mathsf T} G H/4} F(b),\qquad
                    b_a=(GH)_{\pi(a)}/2 ,
$$

$c_m$ 与 $H$ 无关。对 $H'$ 同样置 $c_a=(GH')_{\pi(a)}/2$。方向取 $H_i$ 中的单位向量，(2) 右边的 $|u_a|$ 可用 $C_{i,\pi(a)}/2$，$|b_d-c_d|$ 可用
$\frac12\sum_j C_{\pi(d),j}|H_j-H'_j|$。
因此在均值差的界中，$|H_j-H'_j|$ 的系数为

$$
 \frac12 C_{ij}
   +\frac12\sum_{a,d} C_{i,\pi(a)} C_{\pi(d),j}
       \sum_{\sigma:a\to d} C^\#_\sigma
       \sqrt{\frac{F_{V(\sigma)}(b)}{F(b)}
                 \frac{F_{V(\sigma)}(c)}{F(c)}} ,
 \qquad C^\#_{ad}=C_{\pi(a),\pi(d)} .                               \tag{4}
$$

首项来自配方中的指数。对于每个 $C$，在 (4) 的标记部分逐因子展开
$C=m^{-1}\sum_{k\ge0}(J/(2m))^k$。
各因子对应的格路从左到右串接，槽处只作一次停顿，不添加格边。只把格路和各点的总停顿次数都相同的项合并。以下给出所得权的显式表达。

## 每个到访点的削弱参数

置 $d=N/2$。对 $\gamma$ 访问的每个 $x$ 取 $q_x\in[0,1]$，在作用中用 $p_xs_x$ 代替 $s_x$，其中 $p_x=\sqrt{q_x}$，未访问时取一。以 $Z_H(p)$ 记新配分，定义

$$
 \begin{aligned}
      dA_v(q)&=\frac{q^{d-1}(1-q)^{v-1}}{2^v(v-1)!}\,dq
                        \qquad (v\ge1),\\
      dW_H(\gamma,q)&=
        \left(\prod_{k=1}^l J_{x_{k-1}x_k}\right)
               \frac{Z_H(p)}{Z_H}\prod_{x:v_x>0}dA_{v_x}(q_x).
 \end{aligned}
$$

$A_v$ 的总质量为 $[\prod_{k=0}^{v-1}(N+2k)]^{-1}$，归一后就是 $\operatorname{Beta}(d,v)$。均匀 $N+2v$ 维球面前 $N$ 个坐标的长度平方有此分布，故 $W_H(\gamma,\cdot)$ 的质量为 $w_H(\gamma)$。实际有比 (1) 第一个上界更细的

$$
  \boxed{\quad
      |m_i(H')-m_i(H)|
        \le \sum_j |H'_j-H_j|\sum_{\gamma:i\to j}
                    \int\sqrt{dW_H(\gamma,q)\,dW_{H'}(\gamma,q)} .
  \quad}                                                             \tag{5}
$$

沿用 (4) 的展开。每个槽就是所访问顶点处的一次停顿，可有许多停顿而不走格边。给定格路 $\gamma$ 及各到访点的停顿总数 $k_x\in\{0,\ldots,m\}$，把 $k_x$ 分给 $v_x$ 次到访并选择有序不同槽，方案数恰为
$\binom{k_x+v_x-1}{v_x-1}m!/(m-k_x)!$。
包括全无停顿时 (4) 的第一项。对所删的任一这样槽集 $S$，有

$$
 \frac{F_S(b)}{F(b)}
    =\frac{Z_{m,H,k}}{Z_{m,H}}
         \prod_{x:v_x>0}m^{k_x}
                \frac{\Gamma(m-k_x+d)}{\Gamma(m+d)} ,
$$

其中 $Z_{m,H,k}$ 在各点的半径平方先验中把形状 $m+d$ 换为 $m-k_x+d$，率不变。这由去掉 $k_x$ 个 $|x|^2$ 因子后对半径积分归一得到。因为所选槽的具体编号不影响此比，(4) 按上述组求和，就是下列权在两份场下的几何平均之和

$$
 \begin{aligned}
   W_{m,H}(\gamma,k)
    &=\left(\prod_{a=1}^l J_{x_{a-1}x_a}\right)
        \frac{Z_{m,H,k}}{Z_{m,H}}
            \prod_{x:v_x>0} A_{m,v_x}(k_x),\\
   A_{m,v}(k)
    &=\frac{1}{(2m)^v}\binom{k+v-1}{v-1}
       \frac{\Gamma(m+1)\Gamma(m-k+d)}{\Gamma(m-k+1)\Gamma(m+d)} .
 \end{aligned}                                                       \tag{6}
$$

这里 $\sum_x v_x=l+1$，每一步格边提供 $J/(2m)$，每个停顿多一个 $1/m$，首因子是 $1/(2m)$。

由二项式卷积

$$
       \sum_{k=0}^{m} A_{m,v}(k)
        =\frac{1}{2^v(d)_v}
                          \prod_{s=0}^{v-1}\left(1+\frac{d+s}{m}\right),
       \qquad (d)_v=\prod_{s=0}^{v-1}(d+s).
$$

归一后 $k$ 可按 $q\sim\operatorname{Beta}(d,v)$、$k\mid q\sim\operatorname{Bin}(m,1-q)$ 抽取，直接积分即可验证。固定路时 $1-k_x/m\to q_x$ 依概率成立，给定 $k_x$ 的新半径平方与 $1-k_x/m$ 的均方差为 $O(1/m)$，一致于 $k_x$。作用模长由 $C(1+\sum R_i^2)$ 控制，所有足够大的 $m$ 上相关指数矩一致有界。故 $Z_{m,H,k}$ 与 $Z_H(\sqrt{1-k/m})$ 的差一致趋零，可由任意收敛的 $k/m$ 子列验证。两份权的几何平均在每一格路上遂给出 (5) 的积分。

最后可一致截断格路长度。确实上述 $A_{m,v}$ 的总质量随 $m$ 不增，等于
$\prod_{s=0}^{v-1}[(d+s)^{-1}+m^{-1}]/2^v$。固定足够大的 $m_0$，此乘积在 $m\ge m_0$ 时至多 $C_{m_0}m_0^{-v}$，只须在 $s+d\ge m_0$ 后逐项估计。顶点集固定，取 $m_0>\max_i\sum_j J_{ij}$，再用两份 $Z_{m,H,k}/Z_{m,H}$ 一致有界，便有可和的几何尾。因此 (5) 成立，逐路再用 Cauchy 得 (1)。
