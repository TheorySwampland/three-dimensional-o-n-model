# 最远两腿的相对误差可以保留两个不同的内窗

**研究推导，待复核。** 用[两次放大最远窗](twopole.md#结论)的全部假设。三维最近邻零场球面，$N=3,4$，偶周期磁化率端点，W，磁盒和上指数二，$r\le t\le s$ 为二进尺度，$s g_s/(r g_r)\to1$。先送热力学体积，内端作同样的共同回归和近胞选择，外端是可积二荷牛顿纪录。

## 结论

当 $\liminf q_{rt}>0$ 时，
$$
     \boxed{\qquad
        B_4(h_r,h_t,h_s^2)
            \sim B_4(h_r,h_t^3)\,q_{ts}.
             \qquad}                                                \tag{1}
$$
最远段 $q_{ts}$ 可以趋零。$q_{ts}$ 有正下界时已有[三分量](clip.md#结论)、[四分量](../replica/fourcolor.md#结论)的混合取等，有界倍率用[相对换窗](interlace.md#只留一根近腿时换外窗)。以下令 $q_{rt}\to x\in(0,1]$，$q_{ts}\to0$。$t/r$ 有界时仍用换窗及[两近两远的相对误差](twopole.md#结论)，故可令 $t/r\to\infty$。

## 四个不同的尺度

固定 $0<z<x$，取 $d$ 为 $q_{rd}$ 首次降至 $z$ 以下的二进档。则 $q_{rd}\to z$，$t\ll d\ll s$，因所有子段的比至多 $1+o(1)$，相邻档及任意固定倍率的比趋一。先证明
$$
            \frac{B_4(h_r,h_t,h_d,h_s)}{\sigma_r}
                         \longrightarrow x^2 z .                    \tag{2}
$$

以 $d$ 为观察尺度，令 $D=z_0^4\bar z_{\sqrt{g_d}h_d}$，$w=\bar z_{h_r}+\bar z_{h_t}$。普通母窗可统一改用[便于六面反射的支撑](tower.md#给反射词加一根中间尺度的磁腿)。在充分大固定倍 $d$ 的各坐标面 $\Pi$ 上，
$$
        \|D\|_\Pi\gtrsim\sigma_r g_d^2,\qquad
        \|Dw\|_\Pi\lesssim\sigma_r g_d^{3/2}.
$$
这是[两根近腿的估计](tower.md#两根近腿)，第二式分别用 $r$ 与 $t$ 再相加，常数可依赖于 $x,z$。由该页 (8) 得 $\|Dw^2\|_\Pi\lesssim\sigma_r g_d$，在反射平方的非负展开中直接保留一枚 $h_r$ 和一枚 $h_t$ 即得
$$
       \left\|\frac{z_0^4\bar z_{h_r}\bar z_{h_t}\bar z_{h_d}}
                        {\sigma_r\sqrt{g_d}}\right\|_\Pi\lesssim1 .
$$
与一枚 $d$ 级普通反端相乘后，极限按中心势的倍数读取。确实把该端归一到中心势一，再相对换为 $h_d$，由[已证的混合取等](clip.md#结论)或[四分量证明](../replica/fourcolor.md#结论)及[留一枚近端的三次方](cubicratio.md#结论)，系数为 $24x^3(z/x)$。依[单极传递](tower.md#通量与分段)，把末一枚磁端送到 $h_s$ 即得 (2)。

## 让第三个内窗带任意实系数

记 $u_1=r,u_2=t,u_3=d$，$x_1=1,x_2=x,x_3=z$。在[第一次放大最远窗](twopole.md#第一次放大最远窗)中改用
$$
             F=\sum_{i=1}^3 v_i h_{u_i}+(T/q_{rs})h_s .
$$
同一分式的极限仍给
$$
                         \tfrac32 K(v)P(v)-H(v)Q(v)\ge0             \tag{3}
$$
于所有实 $v$。具体地，$P,H$ 是一枚最远腿的二次式、三次式，$Q,K$ 是两枚最远腿的线性式、二次式。对称多线性系数按 $i\le j\le k$ 写为
$$
 \begin{aligned}
       P_{ij}&=x_i^2 x_j, & Q_i&=x_i^2,
            &H_{ijk}&=x_i^3x_j^2x_k,\\
       K_{ij}&=\lim\frac{B_4(h_{u_i},h_{u_j},h_s^2)}{\sigma_r q_{rs}},
            &K_{ii}&=x_i^5,\qquad
            &0\le K_{ij}&\le 2x_i^3 x_j^2 .
 \end{aligned}
$$
重复指标的 $P,H$ 和只有两种内端的项由[两窗系数](twopole.md#三个尺度的系数)给出。$H_{123}$ 用 (2)。$Q$ 用[三荷两远端相对极限](../radiallaw/ratio.md#结论)，$K_{ii}$ 用[四荷对应极限](twopole.md#结论)，$K_{ij}$ 的上界是[三尺度的二次式上界](tower.md#通量与分段)。先固定 $K_{12}$ 的任一聚点，再对每个 $z$ 各取一次子列，使其余系数有极限。外腿三枚及以上时各项仍由前页 (2) 消去。实 $v$ 由各窗系数从上半平面取边界值得到。

取 $v=(X,Y,w/z)$，令 $z\downarrow0$，下标 $0$ 表只取 $(X,Y,0)$。直接代入，
$$
 \begin{aligned}
     P(v)&\longrightarrow P_0+2w Q_0,& Q(v)&\longrightarrow Q_0,\\
     H(v)&\longrightarrow H_0+3w K_*,& K(v)&\longrightarrow K_0,\\
     K_*&=X^2+2x^2 XY+x^5Y^2 .
 \end{aligned}
$$
特别是 $K_{13},K_{23}=O(z^2)$，无需知道它们的相对极限。于是 (3) 的极限关于 $w$ 为一次式，且对实 $w$ 恒非负。一次系数 $3Q_0(K_0-K_*)$ 必恒为零，故 $K_{12}=x^2$。因 $B_4(h_r,h_t^3)/\sigma_r\to x^3$，这就是 (1)。
