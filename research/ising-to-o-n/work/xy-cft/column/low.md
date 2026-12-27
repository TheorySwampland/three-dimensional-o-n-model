# 低能测试下的局部坏标记

**概率推导，待复核。** 延续[逐块条件与热方程](heat.md)。允许标记同时读真变量和报告，权只取报告的函数。先验可以有相关性，热浴可以用有限字母。对低能量测试，沿任意长路遇到正比例坏点的概率在重权后仍消失。这里需要逐块条件小量，不能只用无条件小量。

## 条件形式

取随机数组 $Y$，有限族 $\mathcal P_l$ 中每个见证为 $l$ 个互异顶点的集合，$|\mathcal P_l|\le N_0 d^l$，$l\ge m$，$d\ge2$。可同时考虑不同的 $l$。坏标记 $b_i\in\{0,1\}$ 不必由 $Y$ 决定。令 $H$ 表至少有一个见证，坏点占比至少 $\gamma>0$。固定种颜色的情形按[路径权的分色](heat.md#条件与结论)处理。先只看一种颜色，另种顶点的标记置零。

对每个本色顶点 $i$ 可分别给出资料 $\mathcal F_i$，使其它本色 $b_j$ 均已知，且 $E[b_i\mid\mathcal F_i]\le\eta$。定义
$$
                  D(f)=\sum_i E\operatorname{Var}(f(Y)\mid\mathcal F_i).
$$
不要求有一份共同条件使各块独立。取 $\eta$ 充分小，仅依赖 $d,\gamma$。则对每个平方可积 $f$，
$$
 \boxed{\qquad
          E[f(Y)^2\mathbf1_H]\le C N_0 e^{-c m}E f(Y)^2
                                     + C D(f)/m .
      \qquad}                                                      \tag{1}
$$
可把 $f$ 直接视为定义在给定概率空间上的任意函数。若分成固定种颜色，最后取各色费用之和，常数也可依赖颜色数。

证明先将 $l$ 限为 $L\le l<2L$，对整个区间的全部见证只用一个权。沿用[路径权 (1)](heat.md#一条路径上的权)的 $Z,q_i$，记 $W=\log Z$；此时
$$
       \sum_i q_i\le2L,\qquad W\le\log N_0+C_d L+\lambda\sum_i b_i q_i .
$$
取 $\lambda\gamma\ge4C_d$，故 $W>\log N_0+\lambda\gamma L/2$ 时 $\sum_i b_i q_i\ge\gamma L/4$。写 $A(t)=E[f^2\mathbf1_{\{W>t\}}]$，$W_i^-,q_i^-$ 为 $b_i$ 置零后的量。由 $W-\lambda\le W_i^-\le W$ 及 $q_i^-\le q_i\le e^\lambda q_i^-$，对上述门槛以上的 $t$ 有
$$
 \begin{aligned}
 \frac{\gamma L}4 A(t)
   &\le e^\lambda\sum_i E[\mathbf1_{\{W_i^->t-\lambda\}} q_i^- b_i f^2]\\
   &\le 2 e^\lambda D(f)+4 e^\lambda \eta L A(t-\lambda).
 \end{aligned}
$$
第二步条件于 $\mathcal F_i$，先减条件均值，再对均值项用坏概率。取 $16e^\lambda\eta/\gamma\le1/2$。若 $\log N_0\le\lambda\gamma L/4$，从 $t=\lambda\gamma L-\lambda/2$ 起至少可迭代 $c_\gamma L$ 次，小 $L$ 直接用平凡界。命中事件使 $W\ge\lambda\gamma L$，因而费用至多 $C e^{-cL} E f^2+C D(f)/L$。若起点数更多，放大为 $C N_0 e^{-c' L}$ 即涵盖平凡界。按 $L=m,2m,4m,\ldots$ 相加得 (1)。用整段见证而非每种长度单独相加，末项才是 $m^{-1}$。

## 有限字母热浴

若每块所读坐标集 $A_i$ 大小不超过固定 $a$，两两无交，$\mathcal F_i$ 至少给出全部 $Y_{A_i^c}$，则
$$
    D(f)\le \sum_i E\operatorname{Var}(f\mid Y_{A_i^c})
          \le C_{a,\kappa}\sum_j E\operatorname{Var}(f\mid Y_{-j})
                                                                    \tag{2}
$$
只需给定其它所有坐标时，每个字母概率至少 $\kappa>0$。第一步是增加条件。第二步先给定块外，块内每个完整字的概率至少 $\kappa^a$，由逐个条件化得到。两个块字逐位更换，中间每一步改动的差平方至多为对应单字条件方差期望的 $2\kappa^{-(a+2)}$ 倍，因当前其它字的概率至少 $\kappa^a$，两种改动的条件概率各至少 $\kappa$。再用至多 $a$ 次的 Cauchy 及不交性即得。

于是对[独立增读的热浴测试](../interior/reveal.md#只给一份细表的代价)，若在同一份 $Z$ 和隐变量上建立了条件稀有性，且 $D(A)/D(Y)$ 有界，按该文 (3) 选择 $t$ 后有
$$
     E_\mu[\mathbf1_H F_t^2]\le
             C\big(N_0 e^{-c m}+m^{-1}\big)\,D(Y)^2 .
$$
这里沿用该文的 $D(A),D(Y)$ 表示两步混合距离。若 $H$ 只读最后的 $Y$ 及由 $Z$ 生成 $Y$ 的私有补数，先把补数包括在标记中，(2) 仍只对 $Z$ 的函数使用，最后一次条件 Jensen 给同一上盖控制 $E_\mu[\mathbf1_H F_Y^2]$。若 $H$ 另读真角，这次 Jensen 不成立。

## 高斯表

取[热演化 (3)–(7)](heat.md#用反向热核传递权)中的 $X_t,g_t$。令 $H_t$ 为相同几何的事件，标记允许另读真角，但对每个 $t$ 都要求本页开头的条件及该文的逐块 Poincaré。$H_t$ 不必由 $X_t$ 生成。则
$$
 \boxed{\qquad
   \int_0^T E[\mathbf1_{H_t}|g_t|^p]dt
       \le C_{p,T,C_P}(N_0 e^{-c m}+m^{-1})E|g_0|^p,
                \qquad 1<p<\infty .
           \qquad}                                                 \tag{3}
$$
对 $p\ge2$，(1) 用在 $f=|g_t|^{p/2}$ 上，(3) 的条件费用按逐块 Poincaré 及坐标无交得
$D(f)\le C_P E|\nabla f|^2$。在上游 (7) 取权恒为一，积分梯度平方至多为 $p E|g_0|^p/(2(p-1))$。一般 $p>1$ 取
$f=(|g_t|^2+\varepsilon)^{p/4}$，用热方程处理 $f^2$。其作为 $g_t$ 的函数的二阶导数为
$$
      p(g_t^2+\varepsilon)^{p/2-2}
                              (\varepsilon+(p-1)g_t^2),
$$
故梯度费用仍有同一上界，右端初值暂以 $E(g_0^2+\varepsilon)^{p/2}$ 代替。取极限及截断即得结论。相比[强度平均 (1)](../aperture/strength.md)，这里没有 $\log m$，并允许不同块的条件资料不同。

[单色报告](heat.md#单色报告)的验证也适用于标记另读块内的真第一坐标，只要其它本色标记在给外部第一坐标及相应私有数后可测。若另读正交色，可在外部第一坐标上补给[未标第二色开边和允许的指定](../risk/orthogonal.md)，但须保持相同的条件坏概率。特别若不同块对第二色符号各自指定了相反的方向，不能直接将这些事件同时作为条件。本页没有证明[完整网的真角标记](../pulse/rigid.md#从有限盒到全部远端)满足上述条件。
