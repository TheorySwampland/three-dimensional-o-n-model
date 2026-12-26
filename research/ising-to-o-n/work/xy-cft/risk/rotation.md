# 分片旋转只付各片角曲率之和

**有限图推导，待复核。** 在[一组有号轴的正背景比较](transport.md)中，把端 $A$ 不重地分成 $A_1,\dots,A_m$。$W$ 先固定到第一色正方向，新增的 $B$ 也固定到这一方向，$A,B,W$ 互不交。可先视作非负场，再取硬钉。记
$$
     T=T(A,B\mid W),\qquad
     S_j=T(A_j,(A\setminus A_j)\cup B\cup W),\qquad S=\sum_j S_j .
$$
$T$ 为三组钉扎的指定混合项，$S_j$ 是把其余标签全放在一起时的普通两端曲率。记两律在 $A$ 的角表密度比为 $h$。对于任意非负读出权 $f$，如[有号端的缺损 (7)](transport.md#一端有号单轴和附加合并)定义
$$
   H_f(\theta)=
        \frac{\int f(a)\,\mu_1(d(a+\theta))}
             {\int f(a)\,\mu_0(d(a+\theta))},
             \qquad d_f(\theta)=\log\frac{h(+)}{H_f(\theta)} .
$$
$\theta\in\mathbb R^m$ 在 $A_j$ 的全部角上加 $\theta_j$。则
$$
            \boxed{\qquad
                 0\le d_f(\theta)
                       \le e^{C(1+S)}(d_f(0)+T).
                       \qquad}                                      \tag{1}
$$
常数不另依赖于 $m$，同一式适用于完整表的任意指定角型 $a$。特别在下列两种情形，均有
$$
                   \boxed{\qquad |\log h_*|\le e^{C(1+S)}T .\qquad} \tag{2}
$$

* 在每个 $A_j$ 内分别指定一张完整角表，各表可各自放在某一闭半圆中，$h_*$ 为该角型处的真实密度比。
* 各片分别选择自己的投影轴，读该轴的有号真值、另一色的片内 FK 开闭，允许在另一色作任意片内合并及指定一批共同号。$h_*$ 为这批资料的密度比，附加事件保留在测度中。还允许在各片分别转到统一坐标后再附加同色等号，只须转后仍属[有号单轴的允许记录](background.md#任意带号横向真坐标)。

## 一个共同下截断

对第一端的任意角型 $a$，沿用[正定核的证明](transport.md#对数的二阶下界)，把两个场写成 $w,\lambda v$，$0\le\lambda\le1$。记 $F(\theta)$ 为所有端角取 $a+\theta$ 时的配分，$m(\theta)=\partial_\lambda\log F(\theta)$，无偏角且全端正向时的同一量记为 $m_+$。令
$$
            D_\lambda(\theta)=F(\theta)(m_+-m(\theta)).
$$
$S_{\lambda,j}$ 是给 $w+\lambda v$ 时的 $S_j$，令 $L_{\lambda,j}=\partial_\lambda S_{\lambda,j}\ge0$。在其余各角偏移已任意指定时，第 $j$ 个变量的速度仍是只转动第 $j$ 片，故 (4) 的计算给
$$
 \partial_j^2\log(D_\lambda+b)
            \ge -S_{\lambda,j}
                   -L_{\lambda,j}\sup_\theta F(\theta)/b,\qquad b>0 .
$$
如[联合整数流的迹比较](integer.md#所有方向只付一次迹)，逐坐标从极大点积分后相加，取 $b$ 降至
$\sup F\sum_j L_{\lambda,j}$。因 $\sum_j S_{\lambda,j}\le S$，得
$$
  \sup D_\lambda\le e^{C(1+S)}
                        \big(\inf D_\lambda+\sup F\sum_j L_{\lambda,j}\big).
$$
整张角环面上的 $\sup F/\inf F$ 至多 $e^{\pi^2 S}$，逐个坐标用[整圈振幅 (1)](../locality/orbit.md#任意整数速度)即可。最后
$$
              \int_0^1\sum_j L_{\lambda,j}\,d\lambda\le T
$$
见[已有标签的净荷](integer.md#带背景时各端的净荷)。这里每个标签在 $A$ 上先作有限纵场，再送至硬钉，故不要求只用 $A$ 的一枚共同相位。对上式积分得完整角型的 (1)。

把任意 $f$ 乘到两份律后，逐坐标整圈比较给角表的两套旋转参考律之比不超过 $e^{2\pi^2 S}$。应用[非负积分的比较 (7)](transport.md#一端有号单轴和附加合并)即证 (1)。按片转到统一的正向半圆后，$d_f(0)\le C T$，此时 $\log h(+)$ 在零与 $2\log(2)T$ 之间。由 (1) 转回得 (2)。若只需逐点密度，先按具体读数选择旋转，再取对应的积分式即可。

## 相同背景下的任意内部补边

设 $G,H$ 为两张原图，其差异仅在两端点都属于 $B$ 的键。也允许分别经 $B$ 外挂非负铁磁自由图。$W$ 的方向始终已固定。两图将 $B$ 全钉向第一色正轴后，$A$ 的全部真角律完全相同。此时 $S_j,T$ 也相同，因为 $B$ 端内的局部作用及外挂图只给常数。对 (2) 的同一批资料，故有
$$
                 \left|\log\frac{d\mu^G_*}{d\mu^H_*}\right|
                                      \le e^{C(1+S)}T.              \tag{3}
$$
尤其在三维临界自由原格标准柱曲率一致有界下，$A$ 若为固定有限张直径 $O(R)$ 的片，片与片、片与 $W\cup B$ 都有固定正比例 $R$ 的间隙，则 $S\le C_*$。若 $W$ 在多道切表上用[独立掩膜](../screen/ground.md#只对横向曲率逐路截断)选取，(3) 的费用按掩膜平均至多 $C'_* T(A,B)\prod_j(1-p_j)$，$T(A,B)$ 在未加背景的原图计算。

这里的分片没有把适用范围扩大到每片中都已有两色异号冲突的完整真角。同一枚保留的未定号在不同片中若经转角变成相反要求，也不能直接当作同色等号。
