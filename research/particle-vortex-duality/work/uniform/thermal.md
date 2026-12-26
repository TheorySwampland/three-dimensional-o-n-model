# 齐次大半径端的真实局部质量微分

**研究推导，待复核。** 在[普通规则格模型](regular.md)上保持 Maxwell 系数不变。先在原作用中对单点二次势求导，得到的首项是一条链邻接的真实面磁通的二次式，流源另有接触导数。整个展开在磁化率边界附近也一致。

## 结论

取 $c,\lambda$ 在各自的正紧段，$v\to\infty$。只在本页记
$$
       y_i=r_i^2-v^2,\qquad t_l=\frac{T\mathbf1_l}{2\pi},
       \qquad \mathcal D_l F(X)
           =\partial_{t_l} F(X)-\frac{(t_l,X)}c F(X),
$$
其中 $T=*d$，$l$ 是原格链，$\partial_{t_l}$ 为面表的方向微分。记 $\partial_i$ 表在势中增加 $\tau_i r_i^2$ 后于零取导，使用随参数改变的真空分母。令 $F$ 为固定阶实磁通单项式乘 $e^{(u+ih,X)}$，$u,h$ 实，允许常数、任意重合。则在任意正方偶环面上，
$$
 \boxed{\quad
 v^4\partial_i[q;F]
     =\frac1{8\lambda}\sum_{l\ni i}
        \left( [q;\mathcal D_l^2 F]
              -[q;F][0;\mathcal D_l^2 1]\right)
       +O_F(v^{-1}).
 \quad}                                                           \tag{1}
$$
右侧仍用原参数的真实磁通。常数不随支撑大小、环面、荷数及其位置而变。对固定单项式次数 $p$，可用 $C_p(1+\|u\|_2+\|h\|_2)^{C_p}e^{C_p\|u\|_2^2}$ 乘 $v^{-1}$。式 (1) 也适用于任一层极限，左边先取局部微分或在极限中按同一局部改权计算。若质量平方参数以 $a^2\tau_i r_i^2/2$ 加入，左侧相应导数为此处的 $a^2/2$ 倍。

取 $F=1$，第一项简化为
$$
       \frac1{8\lambda c^2}\sum_{l\ni i}
         \big( [q;(t_l,X)^2]-[q;1][0;(t_l,X)^2]\big) .            \tag{2}
$$
它非负，由[双副本的带荷核](../gauge/duplicate.md#扇区与源)。对真空 $F=(h,X)^2$ 则为
$$
    \frac1{8\lambda}\sum_{l\ni i}
       \left( 2(t_l,(I-V_v/c)h)^2+
             \frac1{c^2}\operatorname{cum}_4(X_{t_l},X_{t_l},X_h,X_h)
       \right),\qquad X_h=(h,X).
                                                               \tag{3}
$$
$V_v$ 为真实真空协方差。两项各自非负，后一项用[双副本四阶正性](../gauge/duplicate.md#四阶张量及连续极限)。只保留 $(t_l,X)^2$ 会丢掉 (3) 中的交叉项与常数项。

## 小角与径向矩

置 $\varepsilon=1/v$，$w_l=v b_l$。以下一切余项可在任一固定阶矩中使用，且对带荷正测度按真空分母归一。先说明
$$
                     [q;|y_i|^p+|w_l|^p]\le C_p.                   \tag{4}
$$
半径的非负函数以真空控制。负部由无荷 Poisson 表示下删去各入射 $I_j$ 的随机下界得到，因为这些因子随 $r_i$ 不减，$y_i$ 剩下的是中心 $-d_i/(4\lambda)$ 的截断高斯，$d_i=6$。正部按[真实质量的径向矩估计](../current/mass.md#原正测度的粗导数界)，对 $s_i=r_i^2$ 分部积分。具体地，对 $s_i^k$ 积分，在 $E s_i^{k+1}$ 最大处用 Hölder 控制 $s_i^{k-1/2}r_j$，即有 $E s_i^{k+1}\le C_k v^{2k+2}$。再对 $y_{i,+}^k$ 积分，正半轴上的 $r_j/r_i\le r_j/v$，各固定阶范数有界，故
$$
   2\lambda E y_{i,+}^{k+1}
        \le k E y_{i,+}^{k-1}+C_k(E y_{i,+}^{k+1})^{k/(k+1)}.
$$
先用 $k=1$，再依次增大，便得半径结论。

固定半径，临时只关掉 $l$ 这一列的 Maxwell 耦合。给定 $b_l$ 时，Poisson 公式中的该链因子为模一相位乘 $e^{r_i r_j\cos b_l}$，其余 Bessel 因子非负。故对该角的任意非负函数，带荷积分以关掉该列的无荷积分上控。原无荷分母至少为改动分母的 $e^{-C/c}$ 倍，由中心化、Jensen 及 $|b_l|\le\pi$。于是 $r_i,r_j\ge v/2$ 时 $w_l$ 的所有固定阶矩由单链 $e^{r_i r_j\cos b}$ 的高斯尾控制。其余半径的真空概率由 (4) 的径向部分小于任意负幂，故链角结论成立。任意面场线性读数可再用[带荷高斯支配](../lattice/subdivision.md#局部消去紧链角)。

## 两个分部积分

用 $\langle\cdot\rangle_q=[q;\cdot]$。$P$ 是固定次数、固定个位置的 $y,w$ 多项式。沿 $y_i$ 用乘子 $(1+\varepsilon^2 y_i)P$，在零半径自动消除边界。令
$$
    A_{il}=\frac{r_i^2-r_i r_j\cos b_l}{2 v^2},
                  \qquad l=ij.
$$
则有
$$
 \begin{split}
   2\lambda\langle(y_i+\varepsilon^2 y_i^2)P F\rangle_q
      =\left\langle
       \left((1+\varepsilon^2 y_i)\partial_{y_i}P
         +\varepsilon^2 P -\sum_{l\ni i}A_{il}P\right)F
            \right\rangle_q,\\
    A_{il}=\frac{\varepsilon^2}4(y_i-y_j+w_l^2)
                   +\varepsilon^4 P_{il}^{(4)}+O(\varepsilon^6).
 \end{split}                                                       \tag{5}
$$
$P_{il}^{(4)}$ 是固定多项式，具体为
$(y_i-y_j)^2/16+(y_i+y_j)w_l^2/8-w_l^4/48$。对 $|y_i|,|y_j|\le v^2/2$ 直接 Taylor，其余部分用 (4) 及 Cauchy–Schwarz，给任意固定矩意义的余项。

沿 $w_l$ 分部积分得
$$
 \begin{split}
  \langle w_l P F\rangle_q
     &=\langle (\partial_{w_l}P) F\rangle_q
       +\varepsilon\langle P\mathcal D_l F\rangle_q
       +\varepsilon^2\langle B_l P F\rangle_q
       + O_{P,F}(\varepsilon^4),\\
       B_l&=w_l^3/6-(y_i+y_j)w_l/2 .
 \end{split}                                                       \tag{6}
$$
用光滑截断使 $|w_l|<\pi v$，在 $|w_l|\le\pi v/2$ 取一，再用 (4) 去掉截断，连同微分后的多项式损失都可小于任意负幂。公式来自
$\varepsilon r_i r_j\sin(\varepsilon w_l)
=w_l-\varepsilon^2 B_l+O(\varepsilon^4)$，以及 $\partial_{w_l}X=\varepsilon t_l$。因未在主值端点对裸角多项式作周期假设，(6) 也用于奇次 $P$。

从 (5)–(6) 降低 $P$ 的次数，有
$$
     \langle PF\rangle_q=E_*P\,\langle F\rangle_q+O_{P,F}(\varepsilon)
                                                               \tag{7}
$$
其中 $E_*$ 对独立的中心高斯求期望，$y$ 方差 $1/(2\lambda)$，$w$ 方差一。确实左端取出一枚 $y_i$ 或 $w_l$ 后，零阶是高斯递推，所有余项先用 (4) 和高斯支配上界。这是相对于同一磁通读数的局部估计，不要求外围磁通已经存在唯一极限。

## 首个不消失的质量项

记 $C_F(P)=\langle PF\rangle_q-\langle F\rangle_q\langle P\rangle_0$。由 (7) 有 $C_F(P)=O(\varepsilon)$。在 (5) 分别取 $P=1,y_i$ 并减去相应真空项，立即得
$$
         C_F(y_i)=O_F(\varepsilon^3),\qquad
         C_F(y_i^2)=O_F(\varepsilon^3).
$$
把这些界代回 $P=1$ 的式子，四次项用 (7)，有
$$
   2\lambda C_F(y_i)
        =-\frac{\varepsilon^2}4\sum_{l\ni i} C_F(w_l^2)
                                    +O_F(\varepsilon^5).
$$
在 (6) 取 $P=w_l$，再对 $\mathcal D_l F$ 取 $P=1$，并减去真空项。$B_l w_l$ 的贡献用 (7) 消去，故
$$
       C_F(w_l^2)
          =\varepsilon^2\big(\langle\mathcal D_l^2 F\rangle_q
             -\langle F\rangle_q\langle\mathcal D_l^2 1\rangle_0\big)
                            +O_F(\varepsilon^3).
$$
结合 $\partial_i[q;F]=-C_F(y_i)$ 即为 (1)。上述证明只用有限位置上的矩，因而可传递给热力学聚点。固定 $v$ 的局部实参数微分可由同一四次尾或对局部紧段上受控的矩作积分得到。所有估计均先在原积分中微分。

## 同一列的用法

在[规则格参数 (2)–(4)](regular.md#带单极的整个局部窗口)上，取 $v=e^{R^2}$。对 $O(R^3)$ 个位置的有界权求和，$v^4$ 乘的一次真实局部质量响应可在 (1) 右端逐项换成冻结 $N$。误差为 $O(e^{-a R^2})$，允许原页实复组合源。这给出了带荷与真流重叠、单次质量导数的同列公式。

若只看角角色，(2) 是一个局部旋度平方的协方差。若在有限环面上沿全格统一加质量求和，(2) 中每条链计两次，插入为
$$
               \frac1{16\pi^2\lambda c^2}\|T^\mathsf T N\|^2.
$$
改变冻结参数 $c$ 时的插入却为 $\|N\|^2/(2c^2)$。因此要用这份齐次质量响应识别普通温度方向，还需比较两种局部能量的长程投影。局部误差本身不能在无限体积直接对所有站点求和。
