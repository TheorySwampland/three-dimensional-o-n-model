# 用低阶响应的平方和比较两份观测的信息

**有限实验引理，研究推导待复核。** 取同一个输入 $Z$，两份观测分别为 $A,U$，可以来自同一样本的不同局部区域。要比较的是给定外部历史后，两份观测**各自**对终端的互信息。两份观测的噪声不必彼此独立。本页把[整盒的 Hellinger 比较](../replica/entropy.md#在所有好输入上同时比较相对熵)改成两个通道的比较，保留一阶项的具体矩阵。

## 条件

取标准 Borel 空间。在一组好输入 $z$ 上，$A$ 的条件密度 $k_z$ 以固定概率 $\nu$ 为参考。设有 $d$ 维实列向量 $b(x),g(z)$，令
$$
   r_z(x)=1+b(x)^\mathsf T g(z),\qquad
   B=\int b b^\mathsf T\,d\nu,\qquad \int b\,d\nu=0 .
$$
设 $B$ 有限，$g$ 有界。有 $0<\delta<1/8$ 及 $\epsilon\ge0$ 使得
$$
         |r_z-1|\le\delta,\qquad
         \int(\sqrt{k_z}-\sqrt{r_z})^2\,d\nu\le\epsilon^2.            \tag{1}
$$
再设 $U$ 上有 $d$ 维统计量 $u$ 和可逆实矩阵 $M$。写 $K_U(z,\cdot)$ 为其通道。对全部好输入，
$$
  \int u\,dK_U(z)=m+Mg(z)+e_z,\qquad
   \|B^{1/2}M^{-1}e_z\|\le\epsilon_1,\qquad
  \int(u-m)(u-m)^\mathsf T\,dK_U(z)\preceq I .                      \tag{2}
$$
$m$ 是固定向量。令 $p=\|B^{1/2}M^{-1}\|_{\rm op}^2$。以下 $C$ 为绝对常数。

若 $Z$ 只取好值，给定 $Z$ 后终端与历史 $(T,D)$ 同报告 $(A,U)$ 条件独立，则
$$
 \boxed{\quad
   I(A:T\mid D)
    \le (1+C\delta)p\, I(U:T\mid D)
       +C\delta^{-2}(\epsilon^2+\epsilon_1^2)\, I(Z:T\mid D).
 \quad}                                                            \tag{3}
$$

## 平方响应比较

固定好输入上的任意概率 $\pi$。取均值零的实数方向 $v\in L^2(\pi)$，以一条上横线表示按 $\pi$ 平均。写 $k=\overline{k_z}, r=\overline{r_z}$。先比较
$$
     F_A=\int\frac{|\overline{v k_z}|^2}{k}\,d\nu,\qquad
     F_U=\int |E_\pi[v(Z)\mid U]|^2\,d(\pi K_U).
$$
零分母处令被积量为零。置 $L=\{k<1-2\delta\}$。由凸性 $\int(\sqrt k-\sqrt r)^2d\nu\le\epsilon^2$。在 $L$ 上 $\sqrt r-\sqrt k\ge\delta/2$，故
$$
       \nu(L)\le4\epsilon^2/\delta^2,\qquad
       \int_L k_z\,d\nu\le2\epsilon^2+2(1+\delta)\nu(L)
                              \le C\delta^{-2}\epsilon^2 .
$$
对原来的 $k_z$ 作 Cauchy，$L$ 对 $F_A$ 的贡献至多 $C\delta^{-2}\epsilon^2\overline{v^2}$。

在补集上分别对平方根的和与差用 Cauchy，
$$
    |\overline{v(k_z-r_z)}|^2
       \le 2(k+r)\,\overline{v^2(\sqrt{k_z}-\sqrt{r_z})^2}.
$$
除以 $k$ 积分至多付 $C\epsilon^2\overline{v^2}$。主项只用 $k^{-1}\le(1-2\delta)^{-1}$，故
$$
 F_A\le \frac{1+\delta}{1-2\delta}\,
                  |B^{1/2}\overline{v g}|^2
                     +C\delta^{-2}\epsilon^2\overline{v^2} .
$$
按 (2)，
$$
 |B^{1/2}\overline{v g}|
 \le \sqrt p\,\big|E_\pi[(u-m)v]\big|
             +\epsilon_1\sqrt{\overline{v^2}}
 \le \sqrt{p F_U}+\epsilon_1\sqrt{\overline{v^2}} .
$$
最后一步先条件到 $U$ 再按任意单位方向用 Cauchy。再以参数 $\delta$ 拆平方，得到
$$
     F_A\le (1+C\delta)p F_U+
                    C\delta^{-2}(\epsilon^2+\epsilon_1^2)\overline{v^2}.
                                                                    \tag{4}
$$

## 任意输入先验和坏集

取任意两份好输入律 $\pi_0,\pi_1$。在 (4) 中取
$\pi=(1-t)\pi_0+t\pi_1$，
$v=d(\pi_1-\pi_0)/d\pi$，$0<t<1$。推到任一报告后相应密度正是 $v$ 的条件均值。乘 $1-t$ 后积分，三项分别为对应的相对熵，次序是第一参数取 $\pi_1$。这由对 $x\log x$ 的二阶积分余项逐点成立，允许无穷，支配测度可取两份概率的和。将 $\pi_0,\pi_1$ 取为在 $D$ 下及在 $(T,D)$ 下的两份条件律再平均，得到 (3)。

若有概率 $\beta$ 的坏输入，设在坏输入上 $A$ 的通道容量至多 $L$。先给出坏输入的指示位，至多付二元熵 $h_2(\beta)$。再用好输入上的 (3)。在右边 $I(Z:T\mid D)$ 已经包含这枚位，$U$ 项删去指示位至多另增 $h_2(\beta)$。故一般情形在 (3) 加
$$
                 [1+(1+C\delta)p]\,h_2(\beta)+\beta L               \tag{5}
$$
即可。若 $T$ 只取有限个值，$L$ 也可换成其值域基数的对数。

## 两侧近似

另有一个双向版本。设 $|g|\le1$，$|b|\le1$。先在好输入上有
$$
  \left|\sqrt{F_A}-\|B^{1/2}\overline{v g}\|\right|
   \le C\delta\|B^{1/2}\overline{v g}\|+C\epsilon\sqrt{\overline{v^2}}.
                                                                    \tag{6}
$$
这次取 $L=\{k<1/4\}$，故 $\nu(L)\le C\epsilon^2$，两向量
$\overline{v k_z}/\sqrt k$ 和 $b^\mathsf T\overline{v g}$ 在 $L$ 上的二阶范数至多为 $C\epsilon\sqrt{\overline{v^2}}$。在补集上先把分子换成 $\overline{v r_z}$，与上面同样只付此量。将分母换成 $\sqrt r$ 的误差也在此界内，因倒数在 $[1/2,\infty)$ 上为 Lipschitz，且
$\|\sqrt k-\sqrt r\|_2\le\epsilon$。最后把 $1/\sqrt r$ 换成一即得 (6)。

令
$$
      J_B=\tfrac12 E\left\| B^{1/2}\big(E[g\mid T,D]-E[g\mid D]\big)
                                                   \right\|^2 .
$$
按上节在两份输入律之间积分，$\overline{v g}$ 是两条件均值之差，不随 $t$ 改变。以权 $(1-t)dt$ 连同 $(T,D)$ 的律取二阶范数，由三角不等式得
$$
   \left|\sqrt{I(A:T\mid D)}-\sqrt{J_B}\right|
        \le C\delta\sqrt{J_B}
                + C\epsilon\sqrt{I(Z:T\mid D)}.                      \tag{7}
$$
有坏输入时任取 $g$ 在其上的有界延拓，$|g|\le1$。在 (7) 右侧再加 $C\sqrt{h_2(\beta)+\beta(1+L)}$ 即可。事实上，在任一组条件上新增好坏位再估计 $g$，两次条件均值的二阶差至多为 $2\sqrt\beta$，因为在给定的条件下两个值相差至多二，条件方差至多为四倍坏的条件概率。对 $J_B$ 两项分别应用，再去掉坏位的贡献即可。条件互信息在增给好坏位前后相差至多 $h_2(\beta)$，坏位所占部分至多 $\beta L$。
