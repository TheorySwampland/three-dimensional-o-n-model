# 对固定外圈的两份记录按颜色补真角

**研究推导，待复核。** 用[长方体的改写式](../analytic/rewrite.md)中的单份真实联合律 $Q$、字母律 $q$、单格自由概率 $\pi_s$、跨边及报告的对数权 $\mathcal J_D$ 和对数积分 $Z_s^y(D)$。$s$ 是原格边长，以下常数对[同一实际链](../analytic/absolute.md#结论)上一切晚期 $s$ 共同。$B_l$ 在报告格上计半宽。取
$$
    C=B_{2R},\quad U=B_{3R},\quad D=B_{4R},\quad
    K=D\setminus U,\quad \Lambda=B_{8R},
    \qquad I=B_{3R+2L}.
$$
$L$ 为充分大的奇整数，$l=\lfloor L/8\rfloor$，$R\ge C_0 L^4$，常数 $C_0$ 充分大。本页中的 $K$ 仅指外圈。记录 $y,y'$ 在 $\Lambda\setminus C$ 相同。只在 $\Lambda$ 内用到它们。

## 地方抽样

先给 $D$ 排序 $\prec$。$K$ 全部在前，$U$ 中按三个坐标模 $2l+1$ 着色，按色序依次给出，色内任排。对 $i\in I$ 取
$$
   a_i(X,y)=\log\frac{dQ(X_i\mid Y_{i+B_l}=y_{i+B_l},
                                X_{\{j\prec i\}\cap(i+B_l)})}
                                {d\pi_s}(X_i).
$$
每份条件核都取真实律的小盒边缘所给的版本。原格的邻接作用有界，字母有正底，有限集合真角有严格正密度，因而可取各处归一的正核。这里不要求其随 $s$ 一致有界。

给定 $y,y'$ 作以下试验，律记 $T_{y,y'}$。

* 按 $Q(\,\cdot\mid Y_\Lambda=y')$ 抽全份真角 $X'$。取 $X_{U^c}=X'_{U^c}$。
* 对 $i\in U$ 按色序，以密度 $\exp a_i(X,y)$ 补 $X_i$。同色同时独立抽，因同色中任两点相距超过 $l$。

写 $z=X'_{D^c}$。给定 $z$，所得 $X_D$ 相对 $\pi_s^{\otimes D}$ 的密度为
$$
       \nu^z(X_D)= f_K^z(X_K;y')\prod_{i\in U} e^{a_i(X,y)} ,
$$
$f_K^z$ 是按 $Y_D=y'_D$ 并给定 $z$ 后的真实外圈边缘密度。这里用到给足 $D$ 外真角时，外面的字母无须再读。定义
$$
        H=\mathcal J_D(X,y)-\log\nu^z(X_D)-Z_s^{y'}(D;z).
$$
则有两个准确等式
$$
 \boxed{\begin{aligned}
        q_\Lambda(y)/q_\Lambda(y')&=E_{T_{y,y'}}e^H,\\
        H&=\delta\mathcal J_D-\sum_{i\in U}
                     \big(a_i(X,y)-h_{D,i}(X',y')\big).
 \end{aligned}}                                                     \tag{1}
$$
$\delta$ 按无撇减有撇，$h_{D,i}$ 是[顺序补读的真对数密度](../analytic/rewrite.md#补真角的端点对)。确实，对 $X_D$ 积分后所得为 $\exp(Z_s^y(D;z)-Z_s^{y'}(D;z))$，即给定 $z$ 时 $y_D,y'_D$ 概率之比。按给定 $y'$ 的外角律平均，由外面字母相同即得首行。其次，在有撇样本上
$$
     \mathcal J_D(X',y')-Z_s^{y'}(D;z)
        =\log f_K^z(X'_K;y')+\sum_{i\in U}h_{D,i}(X',y').
$$
两边用的是同一 $X_K$，故得次行。这就把积分中的一项完全换到了真实后验下。

## 在同一记录上校准

若 $Y_\Lambda\sim q_\Lambda$，试验取 $y=y'=Y_\Lambda$，则
$$
 \begin{aligned}
   d_{\rm TV}\big(\mathcal L(Y_\Lambda,X),Q_{Y_\Lambda,X}\big)
                                   &\le C R^3 e^{-cL},\\
   Q\{\exists i\in U:\ |h_{D,i}-a_i|>e^{-cL}\}
                                   &\le C R^3 e^{-cL}.
 \end{aligned}                                                       \tag{2}
$$
在真条件下，第 $i$ 次补读的所有近处报告和近处已读真格胞，与地方核完全一致。[预读版本的完整报告环](../analytic/entropy.md#先看补读的局部对数密度)给这两核在真样本上的平均总变差 $C e^{-c'l}$，也可直接沿用[长方体比较的末步](../analytic/rewrite.md#地方补读的例外集)。按最后一格起逐个将真核换为地方核，每次之前的历史都是真历史，故费用可加。对同一真样本上两份密度的对数差用该处的密度比估计，缩小指数得次行。无须对未截幅的对数取试验平均。

## 有限范围

从 $i+B_{L+2}$ 中一份 $(X,y)$ 函数所用的 $U$ 内格胞起步，向前追溯所有地方核的资料。真角每传一步，颜色必严格下降，进入 $K$ 即止。因此所用字母及预给外圈真角都在
$$
                   J_i=i+B_{m},\qquad m=C_1 L^4                  \tag{3}
$$
内，$C_1$ 可取固定整数，$C_0>10 C_1$。抽样私有数仍独立。于是分成两种情形。

* $J_i\subset U$ 时，给定记录后，局部读数的试验分布只依赖 $y_{J_i}$。它在 $T_{y,y}$ 中也相同。
* $J_i$ 碰到 $U^c$ 时，$J_i$ 与 $C$ 不交。所有使用的报告都等于有撇记录，预给真角来自有撇试验。因此该局部读数的分布与 $T_{y',y'}$ 中相同。

有撇读数总是取真实后验。上述分布相同只对每个单独读数使用。不同位置的试验结果无须联合独立。
