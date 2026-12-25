# 对径旋转的 Fisher 信息与两条时间弧

**研究推导，待复核。** 取三维零场铁磁 XY 的周期 $L\times B$，$L\ge4$ 为偶数，时间层旋转记为 $R_\theta$。写 $K$ 为一步转移，$Y=\operatorname{Var}W$ 为时间净绕数方差。本页的 $Y$ 是数，不是报告。这里给出接在[真实消边](read.md)之后的一个带方向的响应公式，并把未设边界的整环角观测写成层间鞅。仍未证明临界点上一致的方差上界。

## 只对一个方向积分

沿用[两道对径消边报告](read.md#消边报告与压强) $Y_t,U_u$ 和交叉协方差 $C_{t,u}$。写 $J$ 为每个二维块中逆时针直角旋转的矩阵。$I(t,u)$ 是仅旋转第一张报告时的 Fisher 信息。则
$$
 \boxed{\begin{aligned}
  4Y &= I(1,1),\\
  I(t,u)&=\mathbb E[(JY_t)^{\mathsf T}C_{t,u}(JU_u)]
        =\int_0^u \mathbb E|C_{t,v}^{\mathsf T}JY_t|^2dv .
 \end{aligned}}                                                       \tag{1}
$$
因此一个 $[0,1]$ 积分就检验[全部热迹界](../../embedding/cover.md)，在这里读旋转方向，不需要交叉协方差的所有奇异值。

对 $t=u=1$，由前文联合密度的平方根 $\Psi=(M^*M)^{L/2}/\sqrt{\operatorname{Tr}K^L}$，转动第一张角的亲和是
$$
  \frac{\operatorname{Tr}((M^*M)^L R_\theta)}
       {\operatorname{Tr}K^L}
   =\frac{\operatorname{Tr}(K^L R_\theta)}{\operatorname{Tr}K^L}
   =\mathbb E e^{\mathrm i\theta W} .
$$
旋转在两个空间上都按逐点的同一角作用于函数，$M$ 与旋转交织。对亲和在零处求二阶导数即得第一行，更换为真实层时是[两层自旋律](../../continuity/overlap.md#一个有限体积等式)的公式。高斯报告的导数由信号有界及高斯尾保证可积。

记 $p$ 为两份报告对纯噪声的密度，$D_1,D_2$ 为两面的同时转动导数。$D_1\log p=-D_2\log p$，且 $D_1\log p=(JY_t)\cdot x_{t,u}$。因此
$$
     I(t,u)=\mathbb E D_1D_2\log p
            =\mathbb E[(JY_t)^{\mathsf T}C_{t,u}(JU_u)] .
$$
首等式按旋转分部积分，次等式按两个报告变量直接求导。给定 $Y_t$ 后 $x_{t,v}$ 随 $v$ 为鞅，初始 $(JY_t)\cdot x_{t,0}=0$。其噪声系数为 $C_{t,v}$，用鞅等距得 (1) 第二行的积分式。$t=0$ 或 $u=0$ 时全部为零。在 $t=1$ 时可用[一侧给出全部角度](../charge/mixed.md#定理)对积分的低精度端给出估计。

## 任意两层间的得分

令 $a,b$ 是按时间正向的两个不同层，距离 $r\in[1,L-1]$。记 $s_a,s_b$ 为相应真层，定义
$$
   j_{ab}=\left.\partial_\theta\log K^r(s_a,R_\theta s_b)
                   \right|_{\theta=0},\qquad v(r)=\mathbb E j_{ab}^2 .
$$
它是只对 $a$ 到 $b$ 这段作一个单位总扭转时的条件得分。则
$$
 \boxed{\begin{gathered}
  \mathbb E j_{ab}=0,\qquad \mathbb E j_{ab}j_{ba}=-Y,\qquad
  v(L/2)=Y,\\
  [a,b]\subseteq[c,d]\ \Longrightarrow\
       \mathbb E[j_{ab}\mid (s_i)_{i\notin(c,d)}]=j_{cd},\qquad
       v(r)\text{ 随 }r\text{ 递减}.
 \end{gathered}}                                                     \tag{2}
$$
包含关系在同一有向时间弧上，长弧严格短于全环。得分均值为零可用反射。两弧分别插入 $\theta,\phi$ 时，配分比是 $\mathbb E e^{\mathrm i(\theta+\phi)W}$，求混合导数得第二式。同理，互不重叠的任意两段即使有间隙，得分乘积均值仍是 $-Y$。在对径处转移核对称且同时旋转不变，$j_{ba}=-j_{ab}$。最后，给定长弧外部后，内部按普通转移桥积分。在短弧上作扭转，相邻的无扭转核都与整体旋转交换，故卷积为 $K^{d-c}(s_c,R_\theta s_d)$。在零角微分给出条件期望式，亦证明单调性。

## 与固定端曲率比较

令 $t_r(B)$ 是相同横截面、长度 $r$ 的固定端柱在两端全对齐时的角曲率。对所有实 $h$，
$$
      \boxed{\quad
       \mathbb E e^{h j_{ab}}\le e^{t_r(B) h^2/2},\qquad
                 v(r)+Y\le t_r(B) .
      \quad}                                                         \tag{3}
$$
第一项还可乘 $\mathbb E e^{\mathrm i hW}\le1$。取 $A$ 为固定的端角表，$F(A)$ 为负对数配分比。将[双角不等式 (3)](../../walsh/finite/opposite.md#任意相位)中的两组角取 $(A+B')/2,(A-B')/2$，得
$$
         F(A+B')+F(A-B')\le 2F(A)+2F(B') .
$$
这里将两端每个外角放到相邻键的偏移，面内权重独立于整体转角，可直接略去。取 $B'$ 为末端的共同小角，除以角平方通过极限，得 $\partial_h^2\log K^r(s_a,R_h s_b)\ge -t_r(B)$ 对所有真层和 $h$ 成立。沿 $h$ 积分两次，
$$
     \frac{K^r(s_a,R_hs_b)}{K^r(s_a,s_b)}
                       \ge \exp(h j_{ab}-t_r(B)h^2/2).
$$
取期望后左侧是 $\mathbb E e^{\mathrm i hW}$，得第一式。在 $h=0$ 两侧再比较二阶项得第二式。若横截面两边、时间长度和弧长都与 $R$ 同阶，则由[周期贴片](../../continuity/winding.md#全部指数矩与固定端曲率)有
$t_r(B)\le C\max_{d\le R}\mathcal T_d$，选 $R$ 为短边，贴片半径必要时再按固定比例缩小。
