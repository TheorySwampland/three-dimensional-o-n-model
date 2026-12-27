# 将远磁腿沿实路径搬过中间磁点

研究推导，待复核。用[轴向尺度](axis.md)的三维零场模型和 $f_r,a_r$，再设偶周期极限空间混合。沿[复间隙插入](../targetclock/insert.md)的坐标或面对角层考虑
$$
              T=\mathbb E[(P^u W)X(P^v S')].
$$
$X,S'$ 为中间和远处的磁分量，$S'$ 允许先过一次相邻层，$W$ 为二范数有限的层向量。设 $1\le r\le R$，$\operatorname{Re}u\ge\eta r$，$\operatorname{Re}v\ge\eta R$，$|v|\le C_0 R$，$0<\eta\le1$，$\eta r$ 充分大。记 $L=\lfloor\eta r/4\rfloor$，$D_*=\|P^L W\|_2$，则有固定 $c>0$ 使
$$
 \boxed{\qquad
          |T|\le C\eta^{-C}D_* f_R
                    \left[f_r+(r/R)^{c\eta}\sqrt{a_r}\right].
       \qquad}                                                      \tag{1}
$$
可以任意横移三处输入。这里需要损失的幂对 $\eta$ 有定量下界，才能在换轴的圆盘上积分。

## 中间点先作任意小的平均

按[复间隙插入 (2)–(3)](../targetclock/insert.md#两侧一起移动)展开。复时间余项由[单腿改进](axis.md#复位移)至多贡献 $C\eta^{-C}D_*R^{-4}f_R$，已小于 (1) 的首项。主项在实平稳链 $(\omega_j)$ 上写为
$$
            \mathbb E[U(\omega_{-b})X_0 V(\omega_b)],
                 \qquad b=\lfloor L/4\rfloor .
$$
这里 $U=P^{u-b}W$，$V$ 为远端主项扣去 $b$ 步实转移。令 $p_1=2+c_1\eta$，$1/p_2=1/4+1/(2p_1)$，则
$$
      \|U\|_2\le D_*,\qquad \|V\|_{p_1}\lesssim\eta^{-C} f_R .
$$
取任意 $0<\delta\le 1$，以不超过 $b\delta/200$ 的最大二幂为 $h$，若无则取 $h=1$。令 $Z$ 为 $X_0$ 在反向格基盒上用 $I-(I-B_h)^6$ 作的平均，$B_h$ 为边长 $h$ 的三维均匀平均。则
$$
 \begin{aligned}
     \|Z\|_p&\lesssim\sqrt p\,(\eta\delta)^{-3/2}\sqrt{a_r}
                                                &&(2\le p<\infty),\\
     |\mathbb E[U(\omega_{-b})(X_0-Z)V(\omega_b)]|
          &\lesssim\eta^{-C}D_* f_R\,\delta^{3/2}\sqrt{a_r}.
 \end{aligned}                                                     \tag{2}
$$
第一行是[实盒矩 (2)](../targetclock/projection.md#格上估计)。第二行按[末段的二进差](../targetclock/insert.md#在磁点上留下一个平均)只加 $d<h$，每项为 $C\eta^{-C} D_* f_R(d/r)^{3/2}\sqrt{a_r}$，其中外腿用改进后的复位移。$h=1$ 时第二行左边为零。取 $\delta=1$ 和 Hölder 已给 (1) 在 $r/R$ 有正下界时的结论。

## 远端向量在实链上的移动

对 $j\ge1$，
$$
        \|V(\omega_j)-V(\omega_0)\|_{p_2}
                   \lesssim\eta^{-C}(j/R)^{1/4} f_R .             \tag{3}
$$
事实上二范数差的平方等于 $2\langle V,(I-P^j)V\rangle$，这里内积取共轭。构成 $V$ 的复时间主算子与 $P$ 对易且在二范数上有界，剩余实间隙至少 $c\eta R$。留出其一半，用 $(1-e^{-jE})e^{-c\eta RE}\lesssim j/(\eta R)$ 得二范数差至多 $C\eta^{-C}(j/R)^{1/2}f_R$。与 $p_1$ 的三角界等分插值即得 (3)。此处比较的是不同实层上的同一函数值。

先用 (3) 把 $V$ 从 $b$ 层搬到 $-b$ 层。按 $2,(1/2-1/p_2)^{-1},p_2$ 用 Hölder，费用至多
$$
             C\eta^{-C}D_* f_R\sqrt{a_r}\,\delta^{-3/2}(r/R)^{1/4}.
                                                                    \tag{4}
$$
记 $Z^*$ 为关于 $-b$ 层的镜像。给定该层两侧条件独立，Cauchy 得
$$
 |\mathbb E[U(\omega_{-b}) Z V(\omega_{-b})]|^2
         \le D_*^2\,\mathbb E[ZZ^*|V(\omega_{-b})|^2].
$$
在这个真实的镜像乘积内再将 $V$ 移至 $-b-m$ 层，$m=\lceil\sqrt{rR}\rceil$。用 (3) 和 (2) 第一行，分别读 $V$ 的差与和的 $p_2,p_1$ 范数，$Z,Z^*$ 的所需阶至多 $C/\eta$。右边除去 $D_*^2$ 后的误差至多
$$
          C\eta^{-C} \delta^{-3} a_r f_R^2 (m/R)^{1/4}.             \tag{5}
$$

## 镜像积与远层

设 $r/R$ 充分小。记 $Q=ZZ^*-\mathbb E[ZZ^*]$，支在以镜面上近点为中心、半径 $C r$ 的格盒。给定 $-b-m$ 层的算子记为 $\Pi$。由[远半空间预测 (1)](../../../ising-to-o-n/work/continuity/prediction.md#结论)，
$$
            \|\Pi Q\|_2\lesssim(r/m)^{1/2}\|Q\|_2 .
$$
对角面同样可用。将预测平方写为与远镜像的协方差后，沿分离两盒的最大坐标在中间反射，对两端各用一次该估计即可。令 $q=p_1/(p_1-2)$，在二范数与 $2q$ 范数的条件收缩之间插值。二范数的比例为 $1/(q-1)\gtrsim\eta$，所以
$$
    \|\Pi Q\|_q\lesssim \eta^{-C}\delta^{-3} a_r(r/m)^{c_2\eta}.
$$
乘上 $\|V\|_{p_1}^2$ 给出中心项。均值乘积中，$Z$ 与镜像的实际距离至少 $c\eta r$，两份系数绝对和有界，故 $|\mathbb E[ZZ^*]|\lesssim\eta^{-2\rho} f_r^2$。由此与 (5) 合计，开方后再加 (2)、(4)，得到
$$
         |T|\lesssim\eta^{-C}D_* f_R
             \big[f_r+\sqrt{a_r}
               \big(\delta^{3/2}+\delta^{-3/2}(r/R)^{c_3\eta}\big)\big].
$$
令 $\delta=(r/R)^{c_3\eta/3}$ 即得 (1)。使用随 $1/\eta$ 增长的阶数时，所取的高矩全是实盒平均的矩。
