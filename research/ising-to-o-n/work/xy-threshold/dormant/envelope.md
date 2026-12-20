# 假设中间温区内对径向可积削弱的稳定性

三维零场最近邻单位圆铁磁，取自由立方盒极限。假定
$\beta_\chi<a_-<a<b<\beta_m$。写 $G_\beta(u-v)=\langle z_u\bar z_v\rangle_\beta$，$|u|=|u|_\infty$，$|e|$ 为边的两端距根 $0$ 的较小距离。一般边表 $J$ 的点积读数记为 $G^J(u,v)$。若只从 $\beta$ 降低有限条键，记
$$
      \lambda(J)=\lim_{|y|\to\infty}\frac{G^J(0,y)}{G_\beta(y)}.
$$
此极限由[局部更改下的一荷极限](../separation.md)存在，仍有 $0\le\lambda(J)\le1$。对无穷多处同时削弱，定义
$$
           \Lambda(J)=\inf_{D\text{ 有限}}\lambda(J|_D),
$$
其中 $J|_D$ 仅在边集 $D$ 内用 $J$，其余为 $\beta$。以下为研究推导，待复核。

## 结论

设 $f(r)\ge0$ 不增，且
$$
                        \sum_{j\ge0} f(2^j)<\infty .
$$
令 $R$ 足够大。对 $|e|\ge R$ 取 $J_e=\beta-f(|e|)$，其余取 $\beta$，记所得表为 $J_R$。存在只依赖固定温带的 $c,C>0$，使
$$
     \boxed{\quad
     \int_a^b [1-\Lambda(J_R)]\,d\beta
        \le C\left[(\log R)^{-1}
                    +\sum_{j\ge c\log R} f(2^j)\right].
     \quad}                                                           \tag{1}
$$
因而几乎每个 $\beta\in[a,b]$ 上，**同时**对任意满足 $0<J_e\le\beta$、充分远时 $\beta-J_e\le f(|e|)$ 的边表，$\Lambda(J)>0$。去掉固定内窗并让内窗扩大，余下全部削弱的 $\Lambda$ 一致趋一，这里一致性针对窗外已有上述包络的边表。边表可以依赖温度，甚至逐样本选取，满测集只依赖给定的 $f$ 和温带。立方平移可让同样结果对每个固定根同时成立。

对[普通臂的剩余半径](../../embedding/association/last-exit.md)有如下推论。在上述满测集上，任意确定的 $0\le t_x\le1$ 满足 $t_x\le f(|x|)$ 于充分远的点，则
$$
             p_x=\sqrt{1-t_x T_x}
             \quad\Longrightarrow\quad
             \Lambda\big((\beta p_x p_y)_{\{x,y\}}\big)>0
                         \qquad\text{几乎必然}.                       \tag{2}
$$
这里 $T_x$ 是实际停留时间，允许 $t_x$ 依赖整条臂。事实上耦合降幅不超过 $2b f(|e|)$，对该固定倍数也取满测集即可。相反，$t_x=1$ 时几乎必然 $\Lambda=0$。例如可取 $t_x=(1+\log(1+|x|))^{-1-\epsilon}$，$\epsilon>0$。本页没有把完整删迹的零结论延至这种随距离减小的强度。

## 从中间壳向所有远端传递

先固定 $\beta\in[a,b]$，$s$ 为充分大的数。考虑 $Q_s$ 内任意有限削弱 $J$，即改动边的端点都在该盒中，甚至可删键。本节写 $G=G_\beta$，$g(r)=G(r e_1)$，$X_r=\sum_{Q_r}G$。取
$$
     H_r=Q_r\setminus Q_{\lfloor r/2\rfloor},\quad
     m_r=\sum_{H_r}G,\quad
     q_r=\frac1{m_r}\sum_{z\in H_r}G^J(0,z).
$$
在 $s^8\le r\le s^{24}$ 的二进半径中，能选出 $m\ge c\log s$ 个，逐个满足
$$
   m_r\asymp X_r,\qquad
   G(z)\asymp X_r/r^3\quad(r/4\le |z|\le 4r).                         \tag{3}
$$
选取仅依赖 $\beta,s$。任取其中至少 $m/2$ 个，记为 $\mathcal I$，则
$$
       \boxed{\quad
       \inf_{|y|\ge s^{60}} \frac{G^J(0,y)}{G(y)}
          \ \ge\ \inf_{r\in\mathcal I} q_r - C/\log s.
       \quad}                                                         \tag{4}
$$
主要之处是 $q_r$ 的系数为一，误差与改动边数及 $q_r$ 的大小无关。

由[自由态位置与红外估计](../../infrared/sharpness/extension.md)和[净流下界](../../infrared/inverse.md)，
$$
      c(1+|x|)^{-3/2}\le G(x)\le C(1+|x|)^{-1},\quad
      c r^{3/2}\le X_r\le C r^2,\quad X_{2r}\le C X_r .
$$
在所取区间内，$X_r$ 的总倍率至少为 $c s^{36-16}$，所以至少 $c\log s$ 个二进步有 $X_r\ge (1+c_0)X_{r/2}$，其中 $c_0>0$ 充分小。此时 $g(r/2)\gtrsim X_r/r^3$，$g(r/8)\lesssim X_r/r^3$，轴向对数凸性和位置比较就给 (3)。

用[二点平移差分](../separation.md#二点的固定平移和好壳)，一步绝对差至多 $C|y|^{-1}g(\lfloor |y|/2\rfloor)$。对 $|y|\ge s^{60},\,z\in H_r$，逐格求和得
$$
                G(y-z)/G(y)=1+O(s^{-6}).
$$
沿所有削弱键积分点积导数，按[能量比较](../../embedding/energy.md#精确比较)及普通配对，上式在改图中仍有
$$
           \frac{G^J(z,y)}{G(y)}=1+O(s^{-5}) .                        \tag{5}
$$
因为每项导数把两个端点分别接到改动边，除以 $G(y)$ 后至多为 $C/r$，共 $O(s^3)$ 项。对两壳 $r<t$，$z\in H_r,w\in H_t$，当 $t\ge 8r$ 时同一差分及 (3) 给
$$
                 G(w-z)\le(1+C r/t)G(w),\qquad
                 G(w)/G(z)\le C r/t.                                \tag{6}
$$
第二条用[单点预测](../../continuity/prediction.md#逐点的尺度比较)。若第一条中差分用到 $g(t/8)$，它在上述好壳上有同一倍率控制。

在 $J$ 图上取两份叠加的 $0\to y$ 背景开迹，测度 $\mathcal M$ 用原图 $G(y)$ 作分母，总质量即 $G^J(0,y)/G(y)$。对访问指示 $I_z$，由[保留次序的二访 (9)](../separation.md#保留顺序的二访界)，
$$
 \begin{aligned}
    \mathcal M(I_z)&=G^J(0,z)G^J(z,y)/G(y),\\
    \mathcal M(I_z I_w)&\le
       \frac{\big(\sqrt{G^J(0,z)G^J(z,w)G^J(w,y)}
                 +\sqrt{G^J(0,w)G^J(w,z)G^J(z,y)}\big)^2}{G(y)} .
 \end{aligned}
$$
只需先在有限图对下述有限个壳作 Cauchy，再把核的上界传入全格。置 $V_r=m_r^{-1}\sum_{H_r}I_z$，由 (5) 得
$$
      \mathcal M(V_r)=q_r+O(s^{-5}),\qquad
      \mathcal M(V_r^2)\le C .
$$
后式用 $G^J\le G$ 和 $\sum_{w\in H_r}G(z-w)\le X_{2r}\lesssim m_r$。对 $r<t$，有
$$
               \mathcal M(V_r V_t)
                   \le q_r+C\big[\sqrt{r/t}+s^{-5}\big].             \tag{7}
$$
确实当 $t\ge8r$ 时，二访界首平方项只放大后两核，用 (5)–(6) 得 $q_r(1+C(r/t+s^{-5}))$，另一平方项至多 $C r/t$，混合项用 Cauchy。较近两壳用二阶矩界吸收。

将 $\mathcal I$ 中半径从小到大记为 $r_1,\ldots,r_M$，取 $V=M^{-1}\sum_j V_{r_j}$。用 $\mathcal M(1)\ge 2\mathcal M(V)-\mathcal M(V^2)$，二进比的几何求和和 (7) 给出
$$
   \frac{G^J(0,y)}{G(y)}
      \ge \frac2M\sum_{j=1}^M q_{r_j}
          -\frac2{M^2}\sum_{j=1}^M(M-j) q_{r_j}-\frac{C}{M}
      = \frac2{M^2}\sum_{j=1}^M j q_{r_j} -\frac{C}{M}.              \tag{8}
$$
权重全为正，和为 $1+1/M$，得到 (4)。尤其 (8) 可直接传递平均后的误差，不用逐温度要求全部壳良好。

## 温度移位与迭代

取 $R_0=R$，选任意确定半径序列 $R_{n+1}\ge R_n^{16}$。在 $R\le |e|<R_{n+1}$ 降低 $f(|e|)$，其余不改，所得图记为 $J_n(\beta)$，同时 $J_{-1}(\beta)\equiv\beta$。写 $s_n=2R_{n+1}$，$\delta_n=f(R_n)$。取 $R$ 充分大使 $2\delta_0\le a-a_-$。要证明存在与远端无关的非负误差 $E_n(\beta)$，使
$$
 \begin{aligned}
   &\inf_{|y|\ge s_n^{60}}\frac{G^{J_n(\beta)}(0,y)}{G_\beta(y)}
                       \ge 1-\sum_{k=0}^n E_k(\beta),\\
   &\int_a^b E_n(\beta)\,d\beta
           \le C\left[\frac1{\log R_{n+1}}
                             +\delta_n\log R_{n+1}\right].
 \end{aligned}                                                         \tag{9}
$$
这个估计还适用于在各段改用任意固定的非负削弱量，只要第 $n$ 段的上界不超过 $\delta_n$，且削弱量不随 $\beta$ 变化。

事实是 $J_n(\beta)\ge J_{n-1}(\beta-\delta_n)$ 逐边成立。令
$$
        D_z(\beta)=\log G^{J_{n-1}(\beta)}(0,z)
                       -\log G^{J_{n-1}(\beta-\delta_n)}(0,z)\ge0 .
$$
因所有中间图逐边不弱于 $a_-$，由单调性和齐次图多项式下界，
$$
             \int_a^b D_z(\beta)\,d\beta
                         \le C\delta_n\log(2+|z|).                   \tag{10}
$$
这只须将积分区间平移，保留两端长度至多 $\delta_n$ 的部分。对本次 $s_n$ 的好壳，$n\ge1$ 时每个 $|z|\ge s_n^8/2\ge s_{n-1}^{60}$，故可在原温度上用前一步 (9)。再用 $1-e^{-t}\le t$ 得
$$
    G^{J_n(\beta)}(0,z)/G_\beta(z)
      \ge 1-\sum_{k<n}E_k(\beta)-D_z(\beta).
$$
$n=0$ 时从恒等比值一启动。对各好壳按 $G_\beta(z)/m_r$ 平均。该权至多 $C/r^3$，由 (3)。将好壳全体用于 (8)，其权重和超过一的部分可先归一到一，因为 $q_r\ge0$。于是可取
$$
 E_n(\beta)=\frac{C}{\log s_n}\left[
                1+\sum_{\substack{r\text{ 为二进半径}\\s_n^8\le r\le s_n^{24}}}
                       \frac1{r^3}\sum_{z\in H_r}D_z(\beta)\right].
$$
这里已经用 $D_z\ge0$ 将依赖温度的好壳放大到了全部候选壳。由 (10) 得 (9)，归纳完成。

对固定 $n$ 令 $y$ 趋远，再让 $n\to\infty$。取 $R_{n+1}=R_n^{16}$，则
$$
     \sum_{n\ge0}\frac1{\log R_{n+1}}\lesssim\frac1{\log R},\quad
     \sum_{n\ge0}\delta_n\log R_{n+1}
        \lesssim \sum_{j\ge c\log R} f(2^j) .
$$
末步在 $(\log_2 R_n)/16\le j\le\log_2 R_n$ 上用单调性。于是 (1) 成立。由单调性几乎每个温度上 $\Lambda(J_R)\uparrow1$。所有受同一包络约束的表在外部都不弱于 $J_R$。再添回固定内窗的严格正削弱至多损失一个有限倍数，见[有限改动的代价](../../embedding/association/tail-cost.md#耗尽次序)，也可直接对各局部键用定荷重数均值界及 Jensen。故主结论成立。关于根的平移，固定平移后把 $f(r)$ 换成 $f(\lfloor r/2\rfloor)$ 即可。

## 负幂和定温后果

若 $f(r)=C_0(1+r)^{-\alpha}$，$\alpha>0$，可改取
$R_{n+1}=\exp(R_n^{\alpha/2})$，则 (9) 给
$$
              \int_a^b [1-\Lambda(J_R)]\,d\beta
                                      \le C_{\alpha,C_0}R^{-\alpha/2}.
$$
因此对每个 $\epsilon>0$，几乎处处 $1-\Lambda(J_R)=O_{\beta,\epsilon}(R^{-\alpha/2+\epsilon})$，沿二进半径用 Markov 及 Borel–Cantelli 即可，随后用单调性补齐。对 $\alpha>0$ 的可数稠密子集和整数 $C_0$ 同时取满测集，可让定温断言对所有负幂包络都成立。

例如在 (2) 中把 $t_x$ 取为 $(1+|x|)^{-\alpha}$。若[相遇的上指数](dimension.md#结论) $s_*>0$ 且 $0<\alpha<s_*$，两条独立普通臂仍有
$$
                \sum_x t_x T_x T'_x=\infty\qquad\text{几乎必然}.
$$
这时在候选温带的满测集上，尽管加权交集发散，按其中一条臂作这个强度的削弱却必然保住另一根远腿。此处缺少由交叠反推远腿损失的上界。[独立桥的 Jensen 比较](../../embedding/association/jensen.md)给出的方向不够作这种反推。
