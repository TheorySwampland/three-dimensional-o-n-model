# 互离两区的角度混合导数在单轴上有无界一次矩

**研究推导，待复核。** 采用[单轴的一阶预测](../arrival/torque.md)的三维最近邻、偶周期磁化率端点、W 和纯牛顿平台的可积纪录。固定有限整数 $N\ge3$。以下只在互离两区各求一次导数，因而没有区域内的二次补偿项。给出一根实轴后的有号响应必须在一次绝对矩下发散，按不同颜色对这一响应作平方展开却趋于零。

## 互离的两个转角

取任意两份非零实光滑紧支函数 $\theta,\psi$，支撑有正距离。实色 $X,Y,Z$ 均含 $\sqrt2$，$w_{ij}=J_{ij}/2$，变轴速率用格点取值 $\theta_i=\theta(i/R)$。用有向位置对记
$$
       M_X^\theta=\sum_{ij} w_{ij}(\theta_i-\theta_j)X_iY_j ,
        \qquad
       M_Z^\theta=\sum_{ij} w_{ij}(\theta_i-\theta_j)Z_iY_j .
$$
$\psi$ 同样。令 $\mathcal Y$ 给出全图的真实 $Y$，定义
$$
       H_{\theta,\psi}
                =\mathbb E[M_X^\theta M_X^\psi\mid\mathcal Y].
$$
若用 $\mathcal R_\theta X_i=-\theta_iY_i,\ \mathcal R_\theta Y_i=\theta_iX_i$，则 $M_X^\theta$ 是对应转角对 Gibbs 指数的导数。沿两区分别在 $X,Y$ 平面转动真实自旋，在零处对所见 $Y$ 的边缘律取混合二阶导数，其相对原律的密度就是 $H_{\theta,\psi}$。对数密度也给同一项，因为两枚一阶导数分别有条件均值零。

则先送热力学、再送格距的下极限满足
$$
               \boxed{\qquad
                    \mathbb E|H_{\theta,\psi}|\to\infty .
                        \qquad}                                     \tag{1}
$$
只在各区读一份实值有界测试再相乘即可见到发散，两个测试的绝对值都可限为一。反之，只在其中一区观察 $Y$ 时，混合项的条件均值恒为零。

另一方面有
$$
      0\le\mathbb E[M_X^\theta M_X^\psi M_Z^\theta M_Z^\psi]
                             \lesssim (R b_R)^2\longrightarrow0 .   \tag{2}
$$
这里的上界在热力学极限中使用。因而给定 $\mathcal Y$ 的余图上的条件协方差
$$
          \mathbb E\operatorname{Cov}\big(M_X^\theta M_X^\psi,\,
                                M_Z^\theta M_Z^\psi\mid\mathcal Y\big)
                                  \longrightarrow-\infty .          \tag{3}
$$
(1)、(3) 也适用于把 $X,Z$ 外的所有实轴都给出的情形。这时余图为真正的零场 XY 图。

## 有界测试

在固定格点、两份转角支撑已相隔至少两格时，任意光滑测试 $F$ 的两次旋转分部给出
$$
           \mathbb E[M_X^\theta M_X^\psi F]
                           =\mathbb E[\mathcal R_\theta
                                             \mathcal R_\psi F] .
$$
因为 $\mathcal R_\theta M_X^\psi=\mathcal R_\psi M_X^\theta=0$。这证明了上面的密度说明，也给出 $\mathbb E H_{\theta,\psi}=0$ 及只读一侧时的结论。

在第一侧取 $j,v$ 使 $p=v\partial_j\theta$ 非负非零，$v$ 紧支于该侧的开集。按[一阶转角 (4)](../arrival/torque.md#一阶转角的预测)选择只读该区 $Y$ 的 $L_n$，所取二进尺度可由足够靠后的固定级起算。即以 $Y$ 代 $Z$ 取同一页的平方表乘子 $W_n^Y$，令
$$
                 L_n=Y_{[v W_n^Y+(N-1)\partial_j v]} .
$$
有
$$
       \limsup_R\left(\|L_n\|_2+
                   \|\mathcal R_\theta L_n-X_{[p]}\|_2\right)
                                  \le C n^{-1/2} .
$$
第二侧取对应的 $q,L'_n$。取小的固定 $\epsilon>0$，令
$$
        F=\sin(\epsilon\sqrt n\,L_n)\sin(\epsilon\sqrt n\,L'_n) .
$$
则
$$
 \frac1{\epsilon^2 n}\mathbb E[H_{\theta,\psi}F]
  =\mathbb E\Big[
       \cos(\epsilon\sqrt n\,L_n)\cos(\epsilon\sqrt n\,L'_n)
                   (\mathcal R_\theta L_n)(\mathcal R_\psi L'_n)\Big] .
$$
用二阶 Cauchy 将后两项换成 $X_{[p]},X_{[q]}$，上极限误差 $O(n^{-1/2})$。两枚余弦与一的差在二阶范数中至多 $C\epsilon$，由磁四阶矩可撤去。故右端下极限至少
$G(p,q)-C\epsilon-C n^{-1/2}$。先定小的 $\epsilon$ 再令 $n$ 任意大，就得到 (1)。同一证明给出不相交的两个 $Y$ 窗上乘积测试的结论。

## 两色的四次式

记
$$
            B_\theta=\frac14\sum_{ij}
                   w_{ij}(\theta_i-\theta_j)^2(X_i Z_j+Z_i X_j).
$$
若 $A$ 支在第二侧，且在全局交换 $X,Z$ 后不变，则
$$
 \begin{aligned}
       \mathbb E[A M_X^\theta M_Z^\theta]
           &=-\mathbb E[A\mathcal R_\theta M_Z^\theta]\\
           &=-\sum_{ij}w_{ij}(\theta_i-\theta_j)\theta_j
                                      \mathbb E[A Z_i X_j]
             =\mathbb E[A B_\theta].
 \end{aligned}
$$
末式对 $i,j$ 交换取平均。取 $A=M_X^\psi M_Z^\psi$，再在另一侧作一次，就有
$$
        \mathbb E[M_X^\theta M_X^\psi M_Z^\theta M_Z^\psi]
                                     =\mathbb E[B_\theta B_\psi].
$$
每个实色矩非负。对支撑内的两条边 $ij,kl$，由[单个实标签的移动 (2)](../twoplane/current.md#移动单个实标签)，
$$
      0\le\mathbb E[X_i Z_j X_k Z_l]
         \lesssim\mathbb E[X_i Z_i X_k Z_k]
         \lesssim b_R^2 .
$$
最后一步在热力学极限用两端正间隙及二荷纪录。于是右边总和至多 $C R^6 R^{-4} b_R^2$，由[红外单位的二荷结论](../summable/charge.md)得 (2)。最后，给定 $\mathcal Y$ 后两份条件均值都等于 $H_{\theta,\psi}$。协方差的期望正是 (2) 左端减去 $\mathbb E H_{\theta,\psi}^2$，得 (3)。

(2) 的消失没有控制条件协方差的负部。若能把该负部的期望一致上控，即可排除这一平台。
