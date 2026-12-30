# 用两根横轴估计同向磁化的单点半径导数

**研究推导，待复核。** 任意有限零场铁磁球面图，$N=3,4$，$\sum_j J_{ij}\le J_*$，自旋含实际半径 $\sqrt{q_i}$，$0<q_i\le1$。用三根正交实轴 $X,Y,Z$，$\zeta=Y+\mathrm i Z$，非负场 $X_h=\sum_i h_i X_i$ 及非负窗 $f$。记
$$
   m_f=\langle X_f\rangle_h,\qquad
   U_i^h(f,v)=\langle\zeta_i^2\bar\zeta_f\bar\zeta_v\rangle_h,\qquad
   G_q(f,v)=\langle\zeta_f\bar\zeta_v\rangle_0 .
$$
场与窗不吸收平方半径。只在求导点要求 $h_i\le J_*$，其余场无上界。则任意 $0<\epsilon<1/2$，
$$
     \boxed{\quad
       q_i|\partial_{q_i}m_f|\le
          C\log^4(2/\epsilon)\ \frac{U_i^h(f,h)}{q_i}
                   +\epsilon\|f\|_1 .
          \quad}                                                   \tag{1}
$$
$C$ 只读 $J_*,N$。因此在同向强场上，支付横向一访即可。末节把一批场强送到无穷，保留**原零场图**的逐项支付。

### 无误差版本

[单端极点分解](../../../../phase-diagram/work/turn/pole.md)和[恢复边缘](../../../../phase-diagram/work/turn/pin.md#恢复边缘)在同样条件下进一步给
$$
         q_i|\partial_{q_i}m_f|\le C\,U_i^h(f,h)/q_i .
$$
前者用下文的两块单调性，不使用本页的多项式近似。对正度数有界的图还有一条短证。在[整星估计 (1)](../../../../phase-diagram/work/enhancement/powers.md)取 $F=X_f$、本点次数一，右边为 $C q_i^{-1} D_f A_i$，再用下文 (2)。因此 (3) 第二行也可同时去掉对数因子和加性误差，原来的极限证明不变。

## 两次转动

写 $A_i=\langle X_i^2-Y_i^2\rangle_h$。先在 $X,Y$ 平面整体转动 $X_iY_i$，再在 $X,Z$ 平面转动 $Z_i Y_i Y_h$，得到
$$
        A_i=\langle X_iY_iY_h\rangle_h
            =\langle Z_iY_iY_h Z_h\rangle_h
            =\tfrac18 U_i^h(h,h).
$$
末式按共同横向转动积分，或展开实配对。只用两种横轴。即使有重复位置也按标签计。按[同向场两块序](../../center-plane/twoblock.md#两个有序测试)，$U_i^h(u,v)$ 对固定非负窗随 $h$ 逐项不增，因横平面在场的正交补内。于是沿 $f$ 的场导数满足
$$
             0\le D_f A_i\le\tfrac14 U_i^h(f,h).                    \tag{2}
$$
下界由 $A_i=q_i-N\langle Y_i^2\rangle_h$ 同样得到。以上不对各边强度求单调性。

## 在被求导点给出两块的长度

令 $\alpha=1-|\zeta_i|^2/q_i$，有
$$
               \operatorname{Cov}_h(\alpha,X_f)
                    =\frac{2}{Nq_i} D_f A_i.
$$
以 $\Psi(b,c)$ 表只在 $i$ 将含场块和横平面的平方长度分别固定为 $b,c$ 后 $X_f$ 的均值。按[给定单处的条件序](../traceaxis/slope.md#其余振幅的条件序)，
$$
                 \partial_b\Psi\ge0,\qquad \partial_c\Psi\le0 .
$$
这里带场时仍然成立。确实两块的方向图分别是同向非负场的 Ising 或圆周及零场圆周，块内振幅的格条件由 Ginibre 及显式半径保持，变动 $b$ 或 $c$ 时对其它点纵块长度的似然比分别递增或递减。含场块的条件磁化亦随该块每个长度递增。

置 $\psi(a)=\Psi(q_i a,q_i(1-a))$，则 $\psi'\ge0$，且固定 $a$ 求导时 $q_i|\partial_{q_i}\psi|\le\psi'$。令 $W(a)$ 为同一条件下的配分，除以删 $i$ 后的配分。$\alpha$ 的律是 $\mathrm{Beta}((N-2)/2,1)$ 乘 $W$ 后再归一。$W$ 一致上下有界，$q_i\partial_{q_i}\log W$ 一致有界，因为 $i$ 的邻场和外场之和有界。微分均值，密度项减掉任意常数后用 $\operatorname{osc}\psi$，得
$$
                      q_i|\partial_{q_i}m_f|\le C\|\psi'\|_\infty.
$$
另一面，取两个独立副本作差，保留 $a'<t<a$ 的部分，或积分 $\psi(a)-\psi(a')$，有
$$
    \operatorname{Cov}_h(\alpha,X_f)
       \ge c \int_0^1 t(1-t)\psi'(t)\,dt .
$$
确实有界比的密度对 Lebesgue 测度有正底，而
$\int_0^t da'\int_t^1(a-a')\,da=t(1-t)/2$。

$W(a), W(a)\psi(a)$ 在 $[0,1]$ 的固定复邻域分别由 $C,C\|f\|_1$ 上控。先给出其余方向，在 $i$ 积分两块均匀方向，则展开中每块的总次数均为偶数，且两块的场长都由 $2J_*$ 控制。绝对收敛给此界。$W$ 的下界传到较小的固定复邻域，故 $\psi'$ 在再缩小的邻域也有后一上界。

以 $n\le C\log(2/\epsilon)$ 次实多项式一致逼近 $\psi'$，误差 $\le c_0\epsilon\|f\|_1$，$c_0$ 充分小。可把 $a=(2+z+1/z)/4$ 代入，在固定环域截 Laurent 展开并用对称性还原。若 $\|\psi'\|_\infty$ 超过误差八倍，由区间多项式 Markov 导数不等式，在一段长 $c/(1+n)^2$ 的区间上 $\psi'$ 至少为最大值一半。该区间上 $t(1-t)$ 的积分至少为 $c/(1+n)^4$。结合 (2) 得 (1)，最大值不超过误差八倍时直接用加性项。

## 一批钉住的位置

取点集 $D$，让其中所有自旋都固定在单位方向 $e_X$，长度改为一。外部保留原半径且无其它场，记所得磁化为 $M_D(f)$。定义
$$
          c_D(v)=\sum_{u\in D}J_{uv}
$$
（这里允许 $v\in D$）。对 $i\notin D$ 有
$$
 \boxed{\begin{aligned}
     M_D(f)&\le \sum_{u\in D} f_u+
                         C\sum_v c_D(v)G_q(v,f),\\
     q_i|\partial_{q_i} M_D(f)|
         &\le C\log^4(2/\epsilon)\sum_v c_D(v)
                          \frac{U_i^0(f,v)}{q_i}
                       +\epsilon\|f\|_1 .
       \end{aligned}}                                               \tag{3}
$$
$G_q,U_i^0$ 都在未钉住的图读取。$i\in D$ 时 $M_D(f)$ 与 $q_i$ 无关。两行都可以只在 $v\notin D$ 求和。

先把 $f$ 在 $D$ 上置零。在原图取 $h_u=t$ 于 $D$，在其它位置取
$$
              h_v=\sum_{u\in D}J_{uv}(1-\sqrt{q_u}) .
$$
$t\to\infty$ 即得所需外部律。对 $q_i$ 的偏导也收敛，因为 $i$ 在外面，所添的场在求导时固定，且只需取有限图的局部插入。对每个固定正半径的表先取此极限。

先用 $m_f=\langle Z_f Z_h\rangle_h$，它来自整体转动。在 $D$ 内同时转动 $X,Z$，得到
$$
       t\sum_{u\in D}\langle Z_f Z_u\rangle_h
         =\sum_{u\in D,v\notin D}
              J_{uv}\langle Z_f(X_u Z_v-Z_u X_v)\rangle_h .
$$
内部边严格消掉。负项内的矩由实配对非负，正项用 $X_u$ 所在块的条件均值至多 $\sqrt{q_u}$ 及另一块二点的非负性。再加外部场贡献，横向二点可去场，给 (3) 第一行，只在 $v\notin D$ 求和。

第二行对 (1) 的 $U_i^h(f,h)$ 作相同处理。以实配对计，
$$
           U_i^h(f,h)=8\langle Y_i Z_i Y_f Z_h\rangle_h .
$$
对 $Y_i Z_i Y_f$ 作上述局部转动，它不含 $D$ 的标签。故
$$
 t\sum_{u\in D}\langle Y_i Z_i Y_f Z_u\rangle_h
    \le\sum_{u\in D,v\notin D}
         J_{uv}\sqrt{q_u}\,\langle Y_i Z_i Y_f Z_v\rangle_h .
$$
这里用给定两块振幅后 $Y_i Z_i Y_f Z_v$ 的角均值非负，亦可用[一枚场端腿 (3)](../fock/outlet.md#有限图)。加上外部场贡献再去场给第二行，也只在 $v\notin D$ 求和。$f$ 在 $D$ 上的原值只需补回磁化的常数项，右侧可依非负性用整窗。

特别是 $u\in D$ 时，$G_q(u,f)/\sqrt{q_u}\lesssim M_D(f)$。确实钉住 $u$ 的实际方向即给左端乘 $N/2$ 的纵磁化，把 $D$ 其余点也钉住同向只会增大它，最后对外补足长度差所给的非负场。对 $D$ 内的真腿可单独用一上界。因而这份上盖在真实路径后来任意多次扣去 $D$ 内的时间时完全不变，同时允许沿其余位置逐项使用一访界。
