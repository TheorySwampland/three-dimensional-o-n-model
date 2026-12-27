# 同胞的两条磁腿及任意固定阶的格点紧性

**研究推导，待复核。** 沿用[四阶格点紧性](mesh.md#设定和结论)的三维最近邻零场、固定有限 $N\ge3$、端点选态、W、宽二荷纪录 $3/2<\rho<2$ 和记号。高阶不再要求有两对变量的非负性，局部放大只用四阶。对确定窗记
$$
       P_m(f_1,\ldots,f_m)
          =\eta^{-m}\kappa_m(F(f_1)^\top Y,\ldots,F(f_m)^\top Y),
          \qquad F(f)=f/\sqrt n .
$$
允许每枚窗在每点独立取实或复色。$\|\cdot\|_\infty$ 以逐点欧氏模计。

## 结论

存在 $\gamma_0>0$，每个固定整数 $m\ge4$、$0<\gamma\le\gamma_0$，若 $\|f_i\|_\infty\le1$ 且 $f_1$ 的各分量满足[四阶格点紧性 (1)](mesh.md#设定和结论)的磁标准差条件或其两种替代条件之一，则
$$
 \boxed{\qquad
       |P_m(f_1,\ldots,f_m)|
                  \lesssim_{\gamma,m}\eta^{3(2-\rho)\gamma/16}.
       \qquad}                                                      \tag{1}
$$
四阶可直接用所引的幂。以零场协方差作 Wick 排序的 $m$ 阶矩有同一结论，把各阶累积量按组相乘即可，非零组至少各有四条腿。特别地，将全部单位球上的逐格窗换成各自在 $R\eta^\gamma$ 级格胞上的平均，归一化后的误差为 (1) 的量级。这是对每个固定阶的统一估计，未以相同常数对阶数求和。

## 非负权放大的代价

沿用所引文的 $S,d,\mu,m(B),L_B,\epsilon$，其中 $m(B)$ 表示边缘质量。写 $a=\mathbf1$，$u=\mathbf1_B$，$L=L_B$，$M=m(B)+\eta^{4\epsilon}$。由[局部质量证明中的 (3)](mesh.md#横向真报告给出的局部质量)在恢复各根 $L$ 以前的三条估计，
$$
 \begin{aligned}
      S(a,a;u,u)&\lesssim L M,\\
      S(a,u;u,u)&\lesssim L^2 M,\qquad d(u)\lesssim L^3 M,
          \qquad M\lesssim L .
 \end{aligned}                                                       \tag{2}
$$
确实当 $b=u/L$ 时，$d(b)+S(a,b;b,b)\lesssim S(a,a;b,b)+\eta^{4\epsilon}\lesssim m(B)/L+\eta^{4\epsilon}$。另有 $|S(a,u;a,u)|^2\le m(B)S(a,u;u,u)$。因此取
$$
            t_B=(L^3 M)^{-1/4},\qquad w=a+t_B u,
$$
便有 $d(w)\lesssim1$。展开中带 $j\ge1$ 根 $u$ 的项至多 $C t_B^j L^{j-1}M=C(M/L)^{1-j/4}$。

任意非负窗 $w$ 有
$$
     |P_m(f_1,\ldots,f_m)|\le m! C^m d(w)^{m/4}
                     \quad\text{若 } |f_i|\le w .                  \tag{3}
$$
这里不需控制 $E(w)$。沿[实锥](../../continuity/cone-source.md#实铁磁图)内单标记 $X=F(f)^\top(-\mathrm iY^0,Y^\perp)$，$f$ 实，$|f|\le C_0w$，所有倒根绝对值四次和由 $-\kappa_4(X)/6\lesssim\eta^4d(w)$ 控制，见[两对变量与六阶](../summable/average.md#六阶)。高于四阶的绝对幂和由四次和的相应幂控制。在时间方向 $2w$ 上加任意逐点模不超过 $w$ 的实扰动仍在闭锥，取最高项及实极化，只耗 $C^m$，拆复色同理。这就得到 (3)。

## 近端合计

令 $r=\eta^\delta$，$0<\delta\le\epsilon/4$，$\delta<1/8$。取至多 $C r^{-3}$ 个直径 $O(Rr)$ 且重叠次数有界的格点集合 $B$。每个 $B$ 取一组单位球上的窗 $f_{1,B},\ldots,f_{m,B}$，其中至少两枚支在 $B$，余下的窗可随 $B$ 任意选择。则
$$
 \boxed{\qquad
      \sum_B |P_m(f_{1,B},\ldots,f_{m,B})|
                        \le m! C^m r^{3(2-\rho)/2}.
       \qquad}                                                      \tag{4}
$$
事实上每个 $B$ 的两根支撑腿可同乘 $t_B$ 后用 (3)。由 $L_B\lesssim r^{3-\rho}$ 及 $\sum_B(m(B)+\eta^{4\epsilon})\lesssim1$，
$$
         \sum_B t_B^{-2}
           \lesssim r^{3(3-\rho)/2}\sum_B \sqrt{m(B)+\eta^{4\epsilon}}
           \lesssim r^{3(2-\rho)/2}.
$$
这里用足了 $\rho<2$。另对盒边宽 $C Rr$ 的带 $B$，有 $L_B\lesssim r$，故 $t_B^{-1}\lesssim r$。只要一根腿支在该带即有 $m! C^m r$ 界。

## 只让一根远端腿移动

以下固定 $m$。第一窗按颜色拆开，固定其中一个实分量 $h$。取网距 $\asymp Rr$ 的乘积型线性帽函数单位分解 $\sum_B\chi_B=1$。每个支撑有直径 $O(Rr)$，再留 $2Rr$ 的外邻域作为 $B$，$\|\nabla\chi_B\|_\infty\lesssim (Rr)^{-1}$，重叠次数有界。将碰到盒界 $2Rr$ 邻域的帽函数合成一项，由上节的单腿界舍去，代价 $O_m(r)$。其余每项把第一窗换成 $h\chi_B$，其它各窗依次改成在 $B$ 外的限制。差中总有两枚窗支在 $B$，所以总费用由 (4) 给出。

固定剩下的一项，记 $M_i$ 为使这一项写成
$$
                     n^{-1}\sum_i h_i\chi_B(i) M_i
$$
的密度，即 $P_m$ 的第一窗取 $n\mathbf1_{\{i\}}$ 乘指定颜色。其余窗取上一步的外部限制。由 (3) 在 $w=a$ 下选相位，$n^{-1}\sum_i|M_i|\lesssim_m1$，不要求各外部窗彼此分离。

令 $\delta<\beta<1/4$，$H=\lfloor R\eta^\beta\rfloor$。对 $\chi_B$ 支撑上的 $i$，在 $H$ 邻域内 $M$ 每个坐标可作固定次数多项式逼近，误差 $O_m(\eta)$。事实上唯一的自由点与其余标记的支撑间隔至少 $Rr$，直接用[固定阶插值](../forecast/spaced.md#固定阶的插值)，在除 $\eta^m$ 以前选精度 $\eta^{m+1}$ 即可。故可用[再生卷积 (5)](mesh.md#只在第一位置作卷积)的权 $w_H$ 将 $M_i$ 换成 $(w_H*M)_i$，在此支撑上逐点误差 $O_{\delta,\beta,m}(\eta)$。

将卷积移给 $h\chi_B$，用 $n^{-1}\sum_i|M_i|\lesssim_m1$，只须估计
$$
           \sup_j\left|\sum_i h_i\,\chi_B(i)\,w_H(i-j)\right|.
$$
由[磁谱比较 (5)](symbol.md#有限盒上的负阶范数)及 $H\le Rr$，权 $n\chi_B(i)w_H(i-j)$ 的一阶范数至多 $C(R/H)^{5/2}$，所求至多 $C\eta^{\gamma-5\beta/2}$。胞平均条件下直接在每胞扣去权的常数值，得到 $C\eta^{\gamma-\beta}$，此处 $\gamma>\beta$。

取 $\delta=\gamma/8$，$\beta=\gamma/5$。至多 $C r^{-3}$ 项远端合计为 $O_{\gamma,m}(\eta^{\gamma/8})$。再加上 (4) 和边界项，得到 (1)。
