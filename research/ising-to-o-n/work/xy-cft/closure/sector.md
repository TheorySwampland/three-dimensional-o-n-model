# 任意强背景时同一侧近半圆的逐角比较

**有限图推导，待复核。** 设 $A$ 为给定整张真角的点表，$w,v$ 是 $A$ 外的非负第一色场。用 $T=T(A,v\mid w)$ 表全对齐硬端 $A$ 与新增场 $v$ 的指定混合曲率。用[半平面磁化 (2)](pick.md#半平面及端角差的权)、[第三象限的因子](quadrant.md#三枚独立角标签)和[横向真表的下盖](orthogonal.md#读到任意第一色号以后再加横场)。

## 整个弧只需避开反向端点

给 $0<\delta\le\pi/2$。若外角 $a$ 全在 $[0,\pi-\delta]$，令 $\mu,\mu'$ 为已有 $w$ 及再增加 $v$ 的真律，则有绝对常数 $c,C>0$，使
$$
 \boxed{\qquad
          T\le c\,\delta^2\quad\Longrightarrow\quad
        \left|\log\frac{d\mu'_A}{d\mu_A}(a)\right|
                              \le C\,\delta^{-2} T .
                \qquad}                                            \tag{1}
$$
也可将这些角共同取负。不计原场到 $A$ 或原场到 $v$ 的费用。不把各个 $a_i$ 取为同一方向。

将 $A$ 全钉零角的配分记作 $Z_0(\theta)$，实际角表下记作 $Z_a(\theta)$，其中只有 $v$ 转到 $\theta$，旧场 $w$ 一直角度为零。定义
$$
 H(\theta)=\log Z_a(\theta)-\log Z_0(\theta),\quad
                  +\equiv\pi/2,\quad -\equiv-\pi/2 .
$$
下标或自变量 $\varnothing$ 表撤去对应的场。

## 一份奇部比较

有
$$
             0\le\frac{Z_a(+)-Z_a(-)}{Z_a(+)+Z_a(-)}
                         \le 4\cot(\delta/2)T .                    \tag{2}
$$
确实对 $Z_a(\theta)$ 作[稳定逼近](quadrant.md#三枚独立角标签)，仍有各个因子
$$
            1+c_j\cos\theta+d_j\sin\theta
          = 1+b_j\cos(\theta-\phi_j),
     \quad 0\le b_j<1,\quad 0\le\phi_j\le\pi-\delta .
$$
这次 $c_j$ 可以负，$d_j\ge0$。因所有其它标签角在上述弧内，根只能在对向弧内。两个端点的差除以和仍至多 $\sum_j d_j$。而
$$
       \sum_j d_j\le 2\sum_j d_j/(1+c_j)
                    =2(\log Z_{a,\rm approx})'(0).
$$
极限的一阶导数等于 $v$ 加权的第二色期望，按[单点 Pick 界 (2)](pick.md#半平面及端角差的权)至多 $2\cot(\delta/2)T$。这就证明 (2)。

## 允许一层配对有负号

写 $B_n^\pm$ 为两角半和半差后使用的一份配对积分。其 $A$ 各角为 $a_i/2$，$w$ 角为零，$v$ 角为 $\pm\pi/4$，$n$ 为各条边的重数。按[纵横交换的四个角](cross.md#纵横交换的四个角)相同的双副本展开，有
$$
 \begin{aligned}
       \sum_n c_n (B_n^\pm)^2&=Z_a(\pm) Z_0(0),\\
       \sum_n c_n B_n^+ B_n^-&=Z_a(0) Z_0(+),
                       \qquad c_n\ge0 .
 \end{aligned}                                                      \tag{3}
$$
每一项 $B_n^+$ 非负。$B_n^-$ 可以为负。两者的端点积仅在 $v$ 到 $A$ 的配对上不同，每条这类路从正号改为负号所乘比值为
$$
       \frac{\cos(a_i/2+\pi/4)}{\cos(a_i/2-\pi/4)}
           =\frac{1-\tan(a_i/2)}{1+\tan(a_i/2)}
                   \in[-\rho,1],\qquad
            \rho=\frac{\cot(\delta/2)-1}{\cot(\delta/2)+1}<1 .
$$
任意多项这种比值的乘积仍在 $[-\rho,1]$。其余端点积都非负不变。故
$$
      -\rho B_n^+\le B_n^-\le B_n^+,\qquad
      B_n^+(B_n^+-B_n^-)
         \le\frac{(B_n^+)^2-(B_n^-)^2}{1-\rho}.
$$
把该式代入 (3) 得
$$
       0\le 1-e^{H(0)-H(+)}
            \le\frac{1-Z_a(-)/Z_a(+)}{1-\rho}
            \le C\delta^{-2}T .                                    \tag{4}
$$
若在第二层简单使用所有配对都非负，只能到 $\pi/2$。这里用每一个负项均有严格的相对损失。

## 比较两个方向的增压

根据[横向真表的下盖 (2)](orthogonal.md#读到任意第一色号以后再加横场)，给实际角 $a$ 后的横向增压不小于全给 $X+$ 后的横向增压。具体地，沿 $vY$ 的场强积分，第二色实际端号均为正，第一色端号可任意。故 $H(+)\ge H(\varnothing)$。于是 (4) 给出
$$
              H(0)-H(\varnothing)\ge -C'\delta^{-2}T
                             \qquad(T\le c\delta^2).
$$
这正是给实际角时的纵向增压较给全正角少多少。全正角给的增压最强，无条件增压与全正角所给的差在 $[0,2\log(2)T]$，见[已有纵场时的对齐端](../risk/background.md#移动一个端分别看另两组)。故 (1) 成立。这里 $\delta$ 固定或按所列参数关系同时变化，未把反向端点取进弧中。
