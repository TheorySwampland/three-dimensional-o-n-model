# 真空上的局域量子插入与整面一阶逼近

**条件定理，研究推导待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$，假设 [W](../normalization.md)、[U](../winding/replace.md)。以下用到由其推出的 [H](../surface/warm.md)、[单盒检验 (P)](../tilt/iterate.md) 及[穿带已知真角的分隔](../transmission/notch.md)。没有使用共形协变、周期热迹或带权压强条件。

令 $\Pi$ 为第三轴时间零的整张格面，$p$ 是全格真自由态。用同一个字母表示区域和该区域的全部真角记录。在 $L^2(p_\Pi)$ 表示中真空为一。先证明

* 给定一圈面角后，内方片和整张远处面的条件总变差随内外边长比趋零而消失。
* 任一有界物理窗内的量子收缩作用真空，其原格整面波函数可用有限物理方片中的二阶单位函数作一阶逼近。
* 在[全部有界局部量子压缩生成的空间](../modular/reset.md#真空生成的部分) $\mathcal K_{\rm loc}$ 中，正交于磁场反射空间的部分只可能来自整面平方不一致可积的序列。具体的等式见 (5)。这里的正交余量尚未排除。

## 中间只须读面角

以格步计，$D_l=\Pi\cap Q_l$，$Q_l$ 为最大范数格盒。取整数 $1\le r<m$，记
$$
     F=D_r,\qquad Z=D_m\setminus F,\qquad C=\Pi\setminus D_m .
$$
对任意记录定义
$$
        \delta(A,B\mid J)=E\,\operatorname{TV}
       \big(p(A,B\mid J),p(A\mid J)\otimes p(B\mid J)\big),
$$
总变差为事件概率差的上确界。则
$$
             \boxed{\qquad
                 \lim_{m/r\to\infty}\delta(F,C\mid Z)=0 .
                   \qquad}                                        \tag{1}
$$
包括 $r$ 有界的情形。由给定资料下的私有处理，可将 $F$ 换为其中任意子片。将 $F$ 的其余部分并入条件亦可，误差至多加倍。后者只需先在给定 $Z$ 时按独立律比较，再对并入条件的部分求边缘作一次三角不等式。没有用任意追加资料的单调性。

### 距面正隙的真盒

在 $r\ll R\ll m$ 取中间尺度，例如 $R=\lfloor\sqrt{rm}\rfloor$。固定 $c>0$，取 $Q_{4R}$ 内、距面至少 $cR$ 的全部真角 $V$。有
$$
       E\,\operatorname{TV}\big(p(V\mid\Pi),p(V\mid Z)\big)\to0 .
                                                                    \tag{2}
$$
先取在正半空间内的部分，将它装入一只边长 $O_c(R)$、距面至少 $cR/2$ 的开立方体 $A_R$。用 [(P) 的完整内端版本](../screen/inside.md#带完整内端的版本)或[整半空间的分箱恢复](../entropy/diagonal.md)，有本侧固定的有限光滑磁窗分箱 $B_R$，使 $(A_R,\Pi)$ 的联合律与只按 $B_R$ 在本侧重抽的律之间总变差的上极限任意小。确实对有界乘积测试先用 [(P) 的任意宽距比](../entropy/grid.md#同一立方体的镜像二次式)，再在整面一端用[固定精度的有限分箱](../../ising-ii/compact.md#两端有限划分)即得总变差。所有箱阈值可避开极限原子。

对任一固定箱指标 $b$，[稀疏漏面的预测 (1)](../separated/aperture.md#整面预测)给
$$
             \|E[b\mid\Pi]-E[b\mid Z]\|_2\to0 .
$$
因为只漏 $O((r/R)^2)$ 的局部面积和 $D_m$ 外部，后者费用参数为 $O(R/m)$。指标可先用固定有界连续函数逼近，按 W 及阈值选择送极限。故对按 $B_R$ 重抽的条件律有 (2)，总变差误差在再给定 $Z$ 时不增加。这一证明对负半空间也成立。

最后给定整面，正负两侧独立。将两个整面条件核分别换为给定 $Z$ 的本侧条件核，平均总变差至多为两项误差之和。再给定 $Z$ 做同样比较，即得两侧联合的 (2)。不要求两侧给定 $Z$ 就独立。

### 在穿带表上留出间隙

在[穿带已知真角的公式 (6)](../transmission/notch.md#回推及真端信息上界)取 $a=1,b=2$，旧白表为空，已知真角为 $Z$，只由固定数目轴向长方体组成。取 $N$ 充分大且固定，若需要二幂条件则在 $[N,2N)$ 中取 $N'$ 使 $R/N'$ 为二幂。由所引参数平均可选一份报告 $Y$ 使
$$
              I(F:C\mid Z,Y)\le C_0 N^{-\eta/2}.
$$
此处 $F,C$ 分别在 $Q_R$ 内及 $Q_{2R}$ 外。关键是用该式**挖去已知真角邻域**的 $Y_U$。其支撑在 $Q_{2R}\setminus Q_R$，到 $Z$ 距离至少 $c_N R$。因 $r/R\to0$ 且 $m/R\to\infty$，到整个 $\Pi$ 的距离也至少为 $c'_N R$，必要时将常数缩小。例如离面小于 $R/2$ 的点若在该壳，其面投影就在 $Z$。

$Y$ 是 (2) 中 $V$ 的私有处理，故 $\delta(F,Y\mid Z)\to0$，这里先固定 $N$。由条件核的三角不等式，
$$
      \delta(F,C\mid Z)\le\delta(F,CY\mid Z)
            \le\delta(F,C\mid Z,Y)+\delta(F,Y\mid Z).
$$
首项由 Pinsker 至多为 $C N^{-\eta/4}$。再送 $N\to\infty$，证明 (1)。由此还可把 (1) 中的 $C$ 扩大到 $Q_m^c$ 的全部原格真角，证明逐字相同。

## 一阶逼近

取支在 $F$ 上的任一量子收缩 $X$，参照[平方根表示](../../ising-ii/plane.md#平面平方根态的局部实现)。在平面角 $x,z,c$ 上，令
$$
        v_{z,c}(x)=\sqrt{p(x\mid z,c)},\qquad
        w_z(x)=\sqrt{p(x\mid z)} .
$$
均对 $F$ 上的 Haar 概率密度取平方根。给定其余角后严格正，因 $F$ 有限。定义
$$
        \eta(x,z,c)=\frac{(Xv_{z,c})(x)}{v_{z,c}(x)},\qquad
        \eta_D(x,z)=\frac{(Xw_z)(x)}{w_z(x)} .
$$
$\eta$ 正是 $X\Omega$ 在整面概率表示中的波函数。则
$$
 \boxed{\quad
        \|\eta\|_2,\ \|\eta_D\|_2\le1,\qquad
        \|\eta-\eta_D\|_1\le 4\sqrt{2\delta(F,C\mid Z)} .
          \quad}                                                    \tag{3}
$$
取 $q=p(z,c)p(x\mid z)$，相对共同底测度 $dx\,p(dz\,dc)$ 的两个密度平方根为 $v,w$。由 Hellinger 不等式 $\|v-w\|_2^2\le 2\delta(F,C\mid Z)$。于是
$$
       \int |\eta\,dp-\eta_D\,dq|
              =\int|v Xv-w Xw|\le2\|v-w\|_2 .
$$
另一方面 $\eta_D$ 在 $p,q$ 两律下均有二阶范数至多一，因为这两律给 $x,z$ **同一边缘**。所以 $\int |\eta_D|\,|dp-dq|\le2\|v-w\|_2$。即得 (3)。这里没有把 $v/w$ 的逆矩当成已知量。

## 正交余量只能落在整面稀有事件上

取任意格距序列 $1/n\to0$ 和自由超滤 $\mathscr U$，$\mathscr L$ 为 $L^2(p_\Pi)$ 的 Hilbert 超积。把[有限物理能量闭包](../modular/duality.md#全部有限能量)记作 $\mathcal K$，投影记为 $P_{\rm f}$。$j\mathcal H$ 是[磁场反射向量的等距像](../modular/product.md#两个方向的格点表示)，记其投影为 $P_{\rm mag}$。令
$$
       \mathscr S=\{[\xi_n]\in\mathscr L:
                         \lim_{\mathscr U}E|\xi_n|=0\}.
$$
$\mathscr S$ 是闭子空间，正是所有一致有界函数列的正交补，反向取各 $\xi_n$ 的相位即可。故 $\mathscr S^\perp$ 是沿超滤平方一致可积的向量列。确实截断给出一个方向，另一方向将向量按二阶逼近为一致有界列。$j\mathcal H\subset\mathscr S^\perp$，因有界连续磁准备的原格整面预测一致有界。

用原格正转移 $A$，置 $T_t=[A^{\lfloor nt\rfloor}]$，$t>0$。在 $\mathcal K$ 上为物理热半群，$\mathcal K^\perp$ 上为零，$t\downarrow0$ 时强收敛到 $P_{\rm f}$，在每个固定能带及其高能补上分别用谱演算即得。每个 $T_t$ 保持 $\mathscr S$，因为 $A$ 是真实条件转移，收缩一阶范数。又保持 $j\mathcal H$，在固定磁准备上平移即可。

若 $f_n$ 为支在固定物理有界面片的一致有界读数，则
$$
                     T_t[f_n]\in j\mathcal H .                     \tag{4}
$$
事实上把该读数移至高度 $\lfloor nt\rfloor$，取一只与零面有严格余量的固定物理立方体包住支撑。按 (P) 的任意宽距比，给定零面的预测可在二阶任意逼近为该立方体内固定有限磁分箱的零面预测，系数有界。沿超滤取系数极限，固定分箱可按 W 用连续磁准备逼近，其反射向量属于 $j\mathcal H$。同一结论也适用于支在该面片的任意二阶有界列的 $\mathscr S^\perp$ 分量。具体地，先在读数本身按固定 $M$ 截断，所得超积向量随 $M\to\infty$ 在二阶中收敛。因为截断模平方期望单调有界，两个截断之间的差平方受两次模平方之差上盖。剩下的向量在 $\mathscr S$ 中，原读数与其截断的一阶误差至多为二阶矩除以 $M$。因此对上述二阶有界列始终有 $T_t[f_n]\in j\mathcal H\oplus\mathscr S$。

现在取任意固定物理有界面窗内的量子收缩列 $X_n$，置 $\xi=[X_n\Omega]$。用 (3) 在放大的固定物理方片 $D$ 中得到局部列 $\xi_D$，二阶范数始终至多一，且随 $D$ 扩大，$\xi-\xi_D$ 的一阶误差趋零。故 $T_t(\xi-\xi_D)$ 亦如此。取 $D$ 趋大的弱收敛子列，所得 $T_t\xi_D$ 的弱极限属于 $j\mathcal H\oplus\mathscr S$。在一致有界函数列上，它与 $T_t\xi$ 全部配对相同。因此 $T_t\xi$ 也在这一闭直和中。令 $t\downarrow0$，得到 $P_{\rm f}\xi$ 在同一空间。由[单次压缩作用真空的稠密性](../modular/reset.md#真空生成的部分)，对所有 $\psi=[\psi_n]\in\mathcal K_{\rm loc}$ 有
$$
      \boxed{\begin{gathered}
             \psi-P_{\rm mag}\psi\in\mathscr S,\\
             \|\psi-P_{\rm mag}\psi\|^2
                   =\lim_{M\to\infty}\lim_{\mathscr U}
                              E (|\psi_n|-M)_+^2 .
           \end{gathered}}                                          \tag{5}
$$
第二行由上述截断分解即得，右侧与代表的选择无关。

例如若 $E_n$ 是面角事件且 $p(E_n)\to0$，而每个 $E_n$ 都只读同一固定物理有界窗，必有 $\lim_{\mathscr U}E[\mathbf1_{E_n}|\psi_n|^2]=0$。这是因为这些事件乘子的正压缩杀死真空，且同远离该窗的压缩对易，后者作用在真空上稠密。更一般地，若事件只读漏掉一个固定开方片的整面，要用该片内的稠密性或其它方法，不能直接从上一句推出。(5) 仍未排除整面上的平方质量逃逸。
