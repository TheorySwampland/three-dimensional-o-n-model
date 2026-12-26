# 每个内层的两个角核都要按幂变小

研究推导，待复核。沿用[逐步换色](switch.md)与[两端凸函数](perspective.md)记号。有限零场四分量图上 $A_i=G_{xi}, B_i=G_{yi}, C_i=H_{xi},D_i=H_{yi}$，两组比值为 $u_i=A_i/B_i,\ v_i=C_i/D_i$。$X=G_{xy},Y=H_{xy}$。$q_k$ 为原球面图的归一 $k$ 次球谐，$q_1=m$。记 $b(a,b')$ 为两数间的开区间。给定水平 $t>0$，在有序边 $j\to i$ 和表 $r$ 上定义测度
$$
   S_t(F)=\frac1m E\sum_{i,j}K_{ij}A_j D_i\,
                   \left|1-\frac t{u_j}\right|
                 \mathbf1_{\{t\in b(u_j,u_i)\}}F(r,j,i).
$$
由[开路切开式 (1)](switch.md#各次经过带一份半径)，这正是同一条真实开路在每次通过时的加权平均。所有水平避开涉及比值的原子即可。$K_{ij}$ 在本页是键强。

## 尾界

对每个整数 $k\ge2$，记 $d=k(k-1)$。任意 $0<\xi<1$ 时，
$$
 \boxed{\begin{aligned}
       S_t(X>\xi)&\le \frac{C_k q_k}{m\,\xi^d}t^{1-k},\\
       S_t(Y>\xi)&\le \frac{C_k q_k}{m\,\xi^d}
                           \big(t^{(k-1)/(2k-1)}+\xi^{k-1}\big).
 \end{aligned}}                                                     \tag{1}
$$
例如沿任意 $m\to0,\ q_2\lesssim m^4,\ q_3\lesssim m^9$ 的图列，对固定 $0<a<1$ 及 $t\asymp m^{1-6a}$ 有 $S_t(1)\to1$，且
$$
   \boxed{\qquad
          X/m^{1+3a},\qquad
          Y/m^{1+(2/5)(1-a)}
             \quad\text{在 }S_t\text{ 归一后均紧}.
           \qquad}                                                  \tag{2}
$$
这给出[整块前缀同阶部分](physical.md#同阶序列)上六个对数单位中的**每一个内层**。第一项用 $k=2$，第二项用 $k=3$，总量由[三枚荷的通过数](switch.md#三枚荷把系数提高到六)得到。第二项也可取 $k=2$，在 $a<4/9$ 时改用更小的 $m^{5/3-a}$。

## 各次同号荷的点态下界

沿用[积分算子 (2)](ladder.md#每对端点的积分算子)的 $R_i^k$，它在第一平面为 $k$ 枚 $x$ 腿，一枚负 $i$ 腿及 $k-1$ 枚负 $y$ 腿。用 $S_i^k$ 表示交换 $x,y$ 的量。给定表有
$$
             R_i^k\ge X^d B_i u_i^k,\qquad
             S_i^k\ge X^d A_i u_i^{-k}.                              \tag{3}
$$
这里 $S_i^k$ 的下标是位置，上标是次数，与通过测度 $S_t$ 不同。证明先用单位角。将 $y$ 当作鬼点，令 $c_j=\langle \omega_x^j\bar\omega_i\bar\omega_y^{j-1}\rangle$。双角 Gram 给
$$
      c_{j+1}c_{j-1}\ge c_j^2
                       \langle\omega_x\bar\omega_y\rangle^2 .
$$
将相邻比相乘，得 $c_k\ge c_1^k c_0^{1-k}\langle\omega_x\bar\omega_y\rangle^d$。乘回半径时右侧额外因子为 $r_x^{k(k-1)/2}r_y^{(k-1)(k-2)/2}\le1$，得到 (3)。位置重合时仍按标签相乘，推导不变。

由[$k$ 阶共同转动](ladder.md#消去对角项)，对 $0\le F\le1$ 且 $\partial_iF\ge0$，有
$$
       E\sum_i R_i^k D_i\partial_iF,\quad
       E\sum_i S_i^k C_i\partial_iF
                     \le E X_k = q_k/(k+1).
                                                                    \tag{4}
$$
第一式的右侧原为 $E[(X_k-k X_{k-1}Y)F]$，第二式相同。换平面后对 $\partial_i F\le0$ 使用 $-\partial_i F$。另外
$$
       E[Y X^{(k-1)^2}]\le E[Y X_{k-1}]
                   =q_k/[k(k+1)]
$$
由圆周幂下界及同号转动。两个平面可交换。

## 在同一通过数上取两个凸函数

对不读有向边的 $F$，取 $f(u)=(u-t)_+$ 作[凸函数分部](perspective.md#凸函数的边差)，得
$$
 \frac m2 S_t(F)=E\sum_i A_iD_i(1-t/u_i)_+\,\partial_i F
          +E F\left[Y\mathbf1_{\{u_x>t\}}
                 -(X-t(2r_y-1))\mathbf1_{\{u_y>t\}}\right].            \tag{5}
$$
选 $F$ 是 $X/\xi$ 从 $1/2$ 到一时由零升到一的截断。由 (3)，在导数支撑上有
$$
       A_i D_i(1-t/u_i)_+\le(2/\xi)^d t^{1-k} R_i^k D_i .
$$
用 (4) 即得第一项所需上界。$u_y>t$ 时 $X>t r_y$，故末项非正。在 $u_x>t$ 时 $X<r_x/t\le1/t$，且 $F$ 非零时 $X>\xi/2$，于是
$$
                Y F \mathbf1_{\{u_x>t\}}
                       \le (2/\xi)^d t^{1-k}Y X^{(k-1)^2}.
$$
这就证明 (1) 第一行。

将 $f$ 减去仿射函数 $u$，边上的凸性余项不变，故还有
$$
 \frac m2 S_t(F)=-E\sum_i B_i D_i \min(u_i,t)\,\partial_i F
       +E F\left[-Y\mathbf1_{\{u_x<t\}}
             +X\mathbf1_{\{u_y<t\}}
             +t(2r_y-1)\mathbf1_{\{u_y>t\}}\right].                 \tag{6}
$$
此时用 $Y/\xi$ 的相同截断，$\partial_i F\le0$。后两项合计至多 $E[XF]\le (2/\xi)^{(k-1)^2} E[X Y_{k-1}]$。第一项用
$$
       \min(u,t)\le t^{(k-1)/(2k-1)}u^{k/(2k-1)}
                \le t^{(k-1)/(2k-1)}(v^k+u v^{1-k})
                  \qquad(u,v>0).
$$
第二个不等式由带权几何平均，$v^k$ 的权为 $(k-1)/(2k-1)$。乘回 $B_i D_i$ 后，由 (3) 的第二平面版本，括号内两项在导数支撑上至多为 $(2/\xi)^d$ 乘第二平面两份同号荷的速度。使用换平面后的 (4) 即得 (1) 第二行。所有截断都可作斜率有界的光滑逼近。

## 两套水平的共同公式

把边方向反过来，同时交换 $x,y$ 及两个平面，令 $T_s$ 表示这样得到的第二套通过测度，再用原来的有向边编号读取。因而
$$
       T_s(F)=\frac1m E\sum_{i,j}K_{ij}A_j D_i
           |1-sv_i|\mathbf1_{\{1/s\in b(v_i,v_j)\}}F(r,j,i).
$$
同一开路只需同一张切开表。在 (2) 的假设下，只要 $m\ll t,s\ll m^{-5}$，就有
$$
    \boxed{\qquad
          S_t\big((1-s v_i)_+\big)
               = T_s\big((1-t/u_j)_+\big)+o(1).
             \qquad}                                                \tag{7}
$$
不取极限时，另有
$$
 \begin{aligned}
       S_t\big((1-s v_i)_+\mathbf1_{\{Y>\xi\}}\big)
                     &\le C_k q_k s^{1-k}/(m\xi^d),\\
       T_s\big((1-t/u_j)_+\mathbf1_{\{X>\xi\}}\big)
                     &\le C_k q_k t^{1-k}/(m\xi^d).
 \end{aligned}                                                      \tag{8}
$$

证明时取 $f(u,v)=(u-t)_+\min(1,s v)$，对 $\sum_i B_i D_i f(u_i,v_i)\partial_i F$ 分部。按[两端凸式](perspective.md#凸函数的边差)的两组微分，边上在 $K_{ij}B_j D_i/2$ 之外的项为
$$
 f(u_j,v_j)-f(u_i,v_i)
        - f_u(u_i,v_i)(u_j-u_i)-f_v(u_j,v_j)(v_j-v_i).
$$
在 $f(u_j,v_i)$ 处分为第一变元的凸性余项和第二变元的凹性余项。代入折线函数，两项各非负。于是
$$
 \begin{aligned}
 \frac m2 \left\{
        S_t\big(F\min(1,s v_i)\big)
             +T_s\big(F(1-t/u_j)_+\big)\right\}
     =E\sum_i B_i D_i f(u_i,v_i)\partial_iF
                          + E F (P_x-P_y),
 \end{aligned}
$$
其中
$$
 \begin{aligned}
 P_x &=
      Y\mathbf1_{\{u_x>t\}}\min(1,s v_x)
            -s X(u_x-t)_+\mathbf1_{\{s v_x<1\}},\\
 P_y &=(X-t(2r_y-1))\mathbf1_{\{u_y>t\}}\min(1,s v_y)
             -s r_y v_y(u_y-t)_+\mathbf1_{\{s v_y<1\}} .
 \end{aligned}
$$
这里 $P_y\ge0$，在 $s v_y<1,u_y>t$ 时两项相减正好为 $s v_y t(1-r_y)$。单坐标分部的通量系数是 $(A_i-t B_i)_+\min(D_i,s C_i)$，沿每个坐标都为 Lipschitz 且端点为零，使用几乎处处导数即得上述式子。令 $F$ 为 (5) 中所取的 $X$ 截断，因 $P_x\le Y\mathbf1_{\{u_x>t\}}$，再丢掉左侧第一项，得 (8) 第二行。反向即得第一行。

令 $F=1$。按 (5) 的端点估计和[三阶通过数](switch.md#三枚荷把系数提高到六)有 $E P_y=o(m)$，$E[Y\mathbf1_{\{u_x\le t\}}]=o(m)$。此外 $s v_x<1$ 意味着 $Y>s(1-r_x)$。由两平面及两端交换后的 $S_s$ 估计，
$$
     \Pr(s v_x<1)\le 2\sqrt{q_2}/s^2,\qquad
     E[Y\mathbf1_{\{s v_x<1\}}]\le C q_2^{5/8}s^{-3/2}.
$$
而 $s X(u_x-t)_+\le s$。故 $E P_x=m/2+o(m)$，再用 $S_t(1)=1+o(1)$ 即得 (7)。该式只联系两种带权通过测度，目前未把这种联系换成同一步同时跨越两个水平的概率。
