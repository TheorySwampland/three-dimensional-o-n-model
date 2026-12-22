# 在同一场强下用体刚度上界平板曲率

三维最近邻单位球面铁磁，$2\le N\le4$，逆温度 $\beta$ 在正紧区间内。取[固定两端的平板](../cylinder/slab.md)相距 $n$ 步，$s_n$ 为每单位面积的相对角曲率。取场轴 $X$、一个横轴 $Y$，齐次场 $hX$ 的横向二点、体刚度记为
$$
        K_h(x)=\nu_h(Y_0Y_x),\qquad
        \rho(h)=\tfrac12 h^2\sum_x x_1^2 K_h(x) .
$$
用 $g(t)$ 表示零场在 $XY$ 平面加时间化学势的体增压。以下是研究证明，待复核。

**结论。** 不论零场是否有序，对 $0<h\le1,\ n\ge1,\ 0<t\le h$，
$$
 \boxed{\quad
        n s_n\le \rho(h)+\frac{C}{hn},\qquad
        \rho_*\le\frac{2g(t)}{t^2}
                   \le \rho(h)+C(t/h)^{2/3} .
       \quad}                                                        \tag{1}
$$
$\rho(h)$ 随 $h$ 不减，且 $\rho(0+)=\rho_*$。这里 $\rho_*$ 取[体化学势的零点二次系数](../../continuity/pressure-reverse.md)。有别于[有序相的弱场屏蔽](../cylinder/screen.md)，这里的场尺度较粗，但常数无须有正的磁化下界。

## 一　固定端到所有远腿的总权

先用周期横截面，面积 $A$，内层 $1,\ldots,n-1$，可取 $n\ge4$。给每个内点加 $hX$，齐向硬端用第一层上的 $u=\beta\mathbf1_{\{i_1=1\}}$ 和末内层上的 $v=\beta\mathbf1_{\{i_1=n-1\}}$ 表示，实际总场为 $H=h\mathbf1+u+v$。令 $K$ 为这根柱上的横向核，$U=Ku$。从左端到第 $j$ 层软场腿的角权和、以及到右端的权分别记为
$$
        a_j=\frac hA\sum_{i_1=j}U_i\quad(1\le j<n),\qquad
        a_n=\frac1A v^{\mathsf T}U,\qquad
        B_k=\sum_{j=k}^n a_j .
$$
所有权非负。则
$$
            B_k\le\frac Ck e^{-c h k}\qquad(1\le k\le n).            \tag{2}
$$

先由 $KH=m$（逐点纵磁化）得 $B_1\le\beta$。对 $k\ge2$，将被计各腿并为一组，去掉其它软腿，横向核逐项不减，见[三、四分量的两端比较](../../ising-ii/vector.md#两端相对角)和[圆周比较](../../lee/phase/rayleigh.md)。对这两组取角速度零与一，内点角速度自左端到第 $k$ 层线性插值，其后恒为一。由格点换元，角代价不超过接触项 $\beta A/k$，包括固定端的外边。故 $B_k\le\beta/k$。

为加入衰减，对 $2\le k\le n-1$ 将第 $k$ 层至末内层的自旋同时作 $XY$ 旋转，对 $\sum_i u_iY_i$ 分部积分。该读数支在第一层，导数为零。转动的场项给 $A B_k$，余下只跨第 $k-1,k$ 层间的切面。每条跨边 $ij$ 上，
$$
    \left|\left\langle
               (X_iY_j-Y_iX_j)\sum_l u_lY_l
             \right\rangle\right|\le U_i+U_j ,
$$
因为条件于 $Y$ 的垂直投影后，其符号为零场铁磁。这是[加权旋转 (1)](../../ising-ii/positive.md#加权旋转)的逐层形式，因而
$$
      B_{k+1}\le B_k\le (\beta/h)(a_{k-1}+a_k)
                    =(\beta/h)(B_{k-1}-B_{k+1}).
$$
从所求位置的一半处用 $C/k$ 启动，每两层衰减因子 $(1+h/\beta)^{-1}$，即得 (2)。特别地
$$
                  \sum_{j=1}^n j^2 a_j\le C/h.                       \tag{3}
$$

## 二　只让两端付边界代价

给第 $j$ 层所有场腿角速度 $j$，右端为 $n$，左端为零。令场腿 $a$ 的强度为 $h_a$，所在内点为 $i_a$，角速度为 $d_a$。全角曲率为
$$
       V=\tfrac12\sum_{a,b}h_a h_b K(i_a,i_b)(d_a-d_b)^2 .
$$
按[源场的 Rayleigh 比较 (1)](../../ising-ii/vector.md#对源强的-rayleigh-比较)及圆周版本，撤去内场只减小此量，故 $n^2 t_n\le V$，$t_n$ 是此截面两硬端的零场曲率。由 (3) 和反射，$V$ 内至少一腿在硬端的部分至多 $C A/h$。

两只软腿的贡献除以 $nA$，在横截面极限至多为 $\rho(h)$。事实上在同一截面的更长齐次场周期柱中另给 $0,n$ 两层加场至全固定，横向核下降，内部就得到 $K$。可用原周期核估计全部软腿，按第一腿求和，位移的时间坐标只需 $|j|<n$，每项权为 $h^2 j^2/2$，选择周期大于 $2n$。送三周期趋于无穷，[正场局部极限和指数尾](../../ising-ii/positive.md)使每行上界至多为全格二阶矩。除以 $nA$ 并取极限即得 (1) 首式。$n<4$ 直接用 $n s_n\le\beta$。

按[平板角上界 (2)、固定中层 (4)](../cylinder/slab.md)，
$$
        \frac{2g(t)}{t^2}
              \le n s_n\,\frac{2(\cosh(nt)-1)}{(nt)^2}.
$$
取 $n=\lceil(ht^2)^{-1/3}\rceil$，有 $nt\le2$，由首式得第二个上界。下界由体二次系数的下确界公式。最后，真实平面零角曲率随 $h$ 不减，固定正场体极限在零频的值为 $\rho(h)$，见[联合增压 (6)](../../continuity/density-energy.md#二与齐次磁场的联合凸性)的有限图证明。故 $\rho(0+)$ 存在且按 (1) 至少为 $\rho_*$。反向在同一联合增压下界中固定 $t$ 令 $h\downarrow0$，得到 $2g(t)/t^2\ge\rho(0+)$，取下确界即证。
