# 两段完整环的相对对数似然相加只损指数尾

**伸缩不动磁聚点上的研究推导，待复核。** 取基本倍率 $\rho$，$a=-\log\rho$，固定物理荷 $\chi$，底能 $d$。$p_n,\nu_n$ 依次是[完整环扩张表](../clock/rate.md#观察和结论)的真空和平稳带荷律，$\bar p_n=\tau_\chi p_n$。$\nu$ 表相容的平稳过程，$\sigma$ 表向内移动一层。记
$$
 \begin{aligned}
        X_n^+&=\log(d\nu_n/dp_n),&
        X_n^-&=\log(d\nu_n/d\bar p_n),\\
        Y_n&=(X_n^+-X_n^-)/2
                    =\tfrac12\log\big(\mu_c(t-\chi)/\mu_c(t)\big).
 \end{aligned}
$$
似然在 $\nu$ 下取。$Y_n$ 的最后写法也适用于根积几乎处处，不需正侧平稳密度为正。

## 结论

存在固定 $C,c>0$，对 $W=X^+,X^-,Y$ 和每个 $m,n\ge1$ 都有
$$
    \boxed{\qquad
       \Pr_\nu\{|W_{m+n}-W_m-W_n\circ\sigma^m|>t\}
                                    \le C e^{-ct}\quad (t\ge0).
         \qquad}                                                   \tag{1}
$$
在两段之间额外空出固定 $g\ge1$ 层而在左侧使用 $W_{m+n+g}$ 时也成立，常数可依赖 $g$。下面先在隔开的两段上证明根积和端点估计。整个证明在扩张表上进行，特别保留各段的实施相位。

## 分离两段的上盖

用 $p_{m|n},\bar p_{m|n},\nu_{m|n}$ 表把 $m+g+n$ 层资料删去中间 $g$ 层所得的律。$\bar p_{m|n}$ 对两段作共同平移。两段的先后方向为从外到内。置
$$
     Q_j=e^{ajd}\sqrt{p_j\bar p_j},\qquad
     Q_{m|n}=e^{a(m+n)d}\sqrt{p_{m|n}\bar p_{m|n}} .
$$
则对任意 $g\ge1$ 有共同上盖
$$
                    Q_{m|n}(1)\le C .                              \tag{2}
$$
为此，取物理零荷的径向标准正交本征基 $e_j$，能量 $\lambda_j$。对两段读数有有号测度分解
$$
    p_{m|n}=\sum_j e^{-ag\lambda_j}\alpha_j\otimes\beta_j,\qquad
       \alpha_j(F)=\langle\Omega,T_{0,m}(F)e_j\rangle,\quad
       \beta_j(F)=\langle e_j,T_{0,n}(F)\Omega\rangle .
                                                                    \tag{3}
$$
由[环转移](../clock/word.md#有限字母的转移)在中间夹空白得到。每个端点向量可在[真空自然正锥](naturalend.md#自然锥上的作用)上按实虚部、正负部分解为至多四个锥中单位球向量的线性组合，系数的模至多一。因此相应变差由四份正端点测度上盖。用[热迹](../copy/purity.md#结论)可见 (3) 绝对收敛。

两份可能不同的自然锥单位球端点代替 $\sqrt{p_j\bar p_j}$ 中的任意两个真空端点时，所得根积质量至多 $C e^{-ajd}$。确实按[逐个更换端点 (1)–(2)](naturalend.md#更换一个端点)归纳一次，用[根积的精确上盖 (1)](rootbound.md#结论)即可。对 (3) 及其平移取变差上盖，用根号次可加性展开。每对项的几何平均在两个区间上各自只改两个端点，积分后由刚才的上盖得
$$
          Q_{m|n}(1)\le
                     C\left(\sum_j e^{-a\lambda_j/2}\right)^2.
$$

还要用两段联合相对各边缘积的密度
$$
                K_\omega=\frac{d\omega_{m|n}}
                                      {d(\omega_m\otimes\omega_n)},
                         \qquad \omega=p,\bar p,\nu.
$$
它们存在，且在 $\nu_{m|n}$ 下有
$$
 \boxed{\qquad
        \int |K_\omega-1|^{b}\,d\nu_{m|n}\le C e^{-c g}
                     \quad(\omega=p,\bar p,\nu)
       \qquad}                                                     \tag{4}
$$
某个固定 $b>0$。事实上，对自然锥单位球向量所给只改一端的 $\gamma$，有
$$
       E_{Q_j}\left(\frac{d\gamma}{dp_j}\right)^{1/2}
        = e^{ajd}\int\sqrt{\gamma\,\bar p_j}\le C.
$$
两真空移位律等价，由[每枚原子正质量](phasefloor.md#结论)或取稍大方环后投影。若分母为 $\bar p_j$，则把上式的 $\gamma$ 也平移即可。按[平稳密度矩 (1)](rootentropy.md#结论)及 Cauchy，上述各密度在 $\nu_j$ 中有共同的 $1/4$ 阶矩。对 (3) 及其平移，去掉真空项，逐项在 $\nu_{m|n}$ 下以 Cauchy 分到两边缘，即得 (4)，可取 $b=1/8$。这里各正端点测度本来就对 $p_j$ 绝对连续，见[自然锥](naturalend.md#自然锥上的作用)。

对 $\nu$ 本身用同样的分解，只把 $T_{0,j}$ 换成 $U_j=e^{ajd}T_{\chi,j}$，$\Omega$ 换成 $v=v_\chi$，基改成本荷的基，$\lambda_j$ 改为高出 $d$ 的能量。单段有号测度的变差至多一，因为[整荷范数收缩 (1)](../oddgain/contraction.md#结论)允许任意有界复测试。将两段各自所有这些测度相对 $\nu_m,\nu_n$ 奇异的部分所支的可数并去掉。它们在联合律中也是零集，剩下为绝对连续的乘积和，故 $K_\nu$ 存在。单段密度的一阶矩已够原来的 Cauchy 估计。取高于底能的谱隙和热迹，得到同一 (4)。

较强的一点是，对任意 $\delta>0$，两段可**各自**选取 $\nu_m,\nu_n$ 质量至少 $1-\delta$ 的集合，使在它们的笛卡尔积上同时有
$$
         |K_\omega-1|\le C_\delta e^{-c g}
                    \qquad(\omega=p,\bar p,\nu)
                                                                    \tag{5}
$$
对 $\nu_m\otimes\nu_n$ 几乎处处成立。确实每段对非底项的单侧密度模按 $e^{-a\lambda_j/2}$ 求和，各和有共同的 $1/4$ 阶矩。用 Markov 取共同有界集，留下 $e^{-a(g-1)\lambda_j}$ 即可。再去掉前述奇异部分的支撑。此论证也允许在带荷两端各换成一根固定范数有界的向量。此时不说新联合律整体绝对连续，只在去掉奇异支撑的同一好集合上，对 $\nu_m\otimes\nu_n$ 取密度，(5) 的主项改为夹入底投影的两份单侧测度密度之积。可同时用固定有限组端点。

## 两侧对数补回负尾

下文仅需固定 $g$。由 (2) 有 $\nu_{m|n}$ 对 $Q_{m|n}$ 的对数密度负尾至多 $Ce^{-t}$。正尾也有[完整环 (1)](rootentropy.md#结论)的 $Ce^{-ct^{3/2}}$ 上盖。确实 $Q_{m|n}$ 支配 $Q_{m+g+n}$ 在此表上的投影乘 $e^{-agd}$，故 (4) 的事件估计可直接用[完整环的底态提取](rootentropy.md#提取底态和密度尾)，只增加固定常数。记 $X^\pm_{m|n}$ 为相应的对数似然。按[两侧和 (3)](rootentropy.md#结论)，有
$$
               X^+_{m|n}+X^-_{m|n}
                     =2a(m+n)d+O_{\exp}(1),
$$
其中 $O_{\exp}(1)$ 表模的尾至多 $Ce^{-ct}$，以下在同一平稳过程中使用并允许有限次相加。

按密度的连乘式，
$$
 \begin{aligned}
 X^+_{m|n}-X^+_m-X^+_n\circ\sigma^{m+g}
                              &=\log K_\nu-\log K_p ,\\
 X^-_{m|n}-X^-_m-X^-_n\circ\sigma^{m+g}
                              &=\log K_\nu-\log K_{\bar p}.
 \end{aligned}
$$
(4) 给 $K_p,K_{\bar p}$ 的正对数指数尾，$K_\nu$ 的负对数尾由自身抽样至多为 $e^{-t}$。故两式都有负向指数尾。又两式的和按三份两侧和公式为 $O_{\exp}(1)$，所以各自也有正向指数尾。

从短表回到完整表，$X^\pm_{m+g+n}-X^\pm_{m|n}$ 的负尾各至多 $e^{-t}$，由给定短表后的条件似然即可。两者之和为固定数 $2agd$ 加 $O_{\exp}(1)$，从而分别为 $O_{\exp}(1)$。同一论证用于任一整段略去首尾固定档数。故在 $m+n$ 层中取 $g=1$，把第二段的第一层略去，再合回去，即得 (1)。当 $n=1$ 时只须略去最后一层后直接比较，一层本身两份对数似然各有指数尾。对 $Y$ 作差即得所称全部结论。
