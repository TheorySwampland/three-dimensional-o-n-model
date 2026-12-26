# 轴向频率矩与同轴真流的带权和

**原格定理，研究推导待复核。** 取[线上的频率检验](line-symbol.md)的温区，$\beta_\chi/2\le b\le\beta_\chi$。$D_s$ 只读[一根坐标轴](sextic.md)，$D_{s+1/2}^\sharp$ 另平均流方向的一个动量。对 $1\le s<4$，$R\ge1$，有
$$
 \boxed{\quad
         D_s(R)\asymp_s R D_{s+1/2}^\sharp(R)
            \asymp_s
               \sum_{1\le l\le R}(l/R)^{2s}l^2 U(l)
                              +R\sum_{l>R} l U(l).
        \quad}                                                              \tag{1}
$$
前一项受后一项上盖的方向对每个固定 $s\ge1$ 仍成立。没有柱、磁极限或质量窗口条件。特别 $s=1$ 时，完整轴向乘子在小频率与**分离**切向流的一道正权和可比，而三次核对应的检验恰相当于 $s+1/2=7/2$ 次的线读数。

## 由轴向频率控制空间和

记右端为 $B_s(R)$。第二个比较是[线频率 (1)](line-symbol.md)。先说明 $D_s(R)\gtrsim_s R^{-2s}$，以便在[点态界 (1)](sextic.md)中把 $d_s$ 换为 $D_s$。由[单位方片](../thermal/symbol.md#硬频和上界)，$k_b(1)$ 有正下界。对固定 $b$，Stieltjes 表示无无穷点原子，故
$$
         k_b(1)-\frac{x(1)}{x(2)}k_b(2)\asymp D_2(1)>0 .
$$
固定 $t>0$ 处，$k_b(t)$ 随 $b$ 连续。确实切去半径 $A$ 以外后是有限和，尾部按[频率侧的分部求和](sixth.md#频率侧)用原始三次空间上界和差分，至多 $C_t/A$。所以 $D_2(1)$ 按上式的差有共同正下界。否则某个极限 $b$ 的差恰为零，这与 $k_b(1)>0$ 及 Stieltjes 式中无无穷点原子矛盾。由 $k_b(1)\le C$，随 $\lambda$ 趋于无穷时平方核相对一次核趋零，紧段正质量即得。

现在 $1\le s<4$。远端 $R\sum_{l>R}l U(l)$ 直接用 $U(l)\le C l^{-3}D_s(l)\le C l^{-3}D_s(R)$。近端沿用[六次和去对数](sixth.md#对数的去除)的证明，给出替换以说明指数范围。取 $R=2^n,r_j=2^j$，以
$$
             w_j=r_j^{3+2s}N(r_j),\qquad B=R^{2s} D_s(R)
$$
代替原权。层和用
$$
       \sum_{j=0}^n r_j^{1+2s} P_b(\max(1,\lfloor t r_j\rfloor))
                                                \le C_{s,t} B .
$$
在 $E\le1$ 时按原证明求和得 $C_{s,t}\min(R^{2s},E^{-2s})$，在 $E>1$ 从 $t r_j\ge 2s+4$ 起按 $C_{s,t}e^{-sE}$，其余有限项由 $B\gtrsim_s1$ 支付。取 $0<\epsilon<\min(1,8-2s)$，相同的有权半径选择在反设 $\sum w_j/B\to\infty$ 下给出非零极限。其切向层和全零，短距增长指数 $3+2s+\epsilon<11$，远端指数 $3+2s-\epsilon>3$，[八次项排除](octave.md)矛盾。故 $\sum w_j\le C_s B$。按[两轴比较](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)将 $N$ 换为 $U$ 并放宽固定倍数半径，即为 (1) 所需的近端上界。一般 $R$ 向上取二幂。

## 由空间和控制任意整数次的轴读数

固定正整数 $k$。取光滑非负 $\phi$，积分一，支于 $(1/(2k),1/k)$。令 $x_j=x(jt/R)$，有
$$
     D_k(R)\asymp_k\int\phi(t)
            \sum_{j=1}^k c_{j,R}(t)k_b(jt/R)\,dt,\qquad
      c_{j,R}(t)=\frac{(-1)^{k-1}x_R^k}{x_j\prod_{h\ne j}(x_j-x_h)}.
$$
逐谱点求和得 $x_R^k/\prod_j(x_j+\lambda)$，与所需核一致可比。各 $c_{j,R}$ 在所用区间任意固定阶导数一致有界。

令 $\psi_R(z)=\int\phi(t)\sum_j c_{j,R}(t)\cos(jtz)\,dt$，这是一致快降的偶函数。在 $1/R\le |z|\le1$，
$$
                     |\psi_R(z)-\psi_R(0)|\le C_k |z|^{2k}.
$$
事实上每个 $1\le l<k$ 的 Taylor 项系数为 $O(R^{2l-2k})$。令 $g(x)=(2\arcsin(\sqrt x/2))^2$，$g(x_j)=(jt/R)^2$，则相应系数只须界住 $R^{2l}x_R^k$ 乘 $g(x)^l/x$ 的 $k-1$ 阶差商。该函数在零附近解析，故上界成立。

从横向轴减去恒为零的纵向轴，以[两轴的空间式 (7)](../current/difference.md#两根轴排除库仑项)得到
$$
         D_k(R)\asymp_k
            \sum_x K_{00}(x)
                    \big(\psi_R(x_1/R)-\psi_R(x_0/R)\big).
$$
在 $1\le|x|\le R$ 括号至多 $C_k(|x|/R)^{2k}$。在厚度倍增壳 $|x|\asymp l>R$，对任一坐标的快降因子取绝对值求和只付 $C R l^2$。该壳上 $|K_{00}|$ 由 $C U(\lfloor c l\rfloor)$ 上盖，用中面反射和法向与切向比较。各尺度按二进单调回到普通和，有限步只付 $C R^{-2k}$，由 $U(1)\gtrsim1$ 吸收。故 $D_k(R)\le C_k B_k(R)$。

## 任意实次

取整数 $k>s\ge1$。逐 $\lambda$ 在 $\lambda\le1$ 时选择 $r_j$ 同阶于 $\min(R,1/\sqrt\lambda)$，$\lambda>1$ 时用 $k_b(1)\le C$，得
$$
             D_s(R)\le C_{s,k}\left(
                 R^{-2s}+
                   \sum_{1\le r_j\le R}(r_j/R)^{2s}D_k(r_j)\right).
$$
将 $D_k$ 换成 $B_k$，逐个 $l$ 先对 $r_j$ 求和。$r_j\ge l$ 部分按 $2k-2s>0$ 的几何和，$r_j< l$ 部分按 $2s+1$ 的几何和，合计至多 $C_{s,k}B_s(R)$。这就给出不要求 $s<4$ 的一向估计。
