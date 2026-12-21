# 旋转分部积分的最小代价和两种历史

取有界实信号 $X$，每点两个坐标，律在共同角旋转下不变。写 $\Omega$ 为各点同时转正直角的实反对称矩阵。记 $P_s$ 为 $\sqrt s X+Z$ 的律，$Z$ 为独立标准高斯。以下用同一个量比较[两端删链](rotation.md)、[确定性报告输运](flow.md)和真实布朗报告历史。

## 等价刻画

给定 $1<p<\infty$，记 $p'=p/(p-1)$，$\|\cdot\|_*$ 为核范数（奇异值之和），$D F$ 的第 $i,j$ 元是 $\partial_j F_i$，$\operatorname{skew} B=(B-B^\top)/2$。令
$$
       \mathcal A_p(P)=
          \sup_F\frac{\left|\int(\Omega y)\cdot F(y)\,dP(y)\right|}
                {\big\|\|\operatorname{skew} D F\|_*
                                 \big\|_{L^{p'}(P)}} ,
$$
取有光滑紧支分量的实向量场，分母为零时要求分子也为零，否则值为无穷。对这里的 $P=P_H$，
$$
  \boxed{\quad
     \mathcal A_p(P)=
        \min_{\substack{B^\top=-B\\ -\operatorname{div}(P B)=P\,\Omega y}}
                       \big\|\|B\|_{\rm op}\big\|_{L^p(P)} .
    \quad}                                                         \tag{1}
$$
散度逐行取，约束按分布理解。下文给出有限上界。对任一个可行矩阵场，分部积分、核范数对偶及 Hölder 给一个方向。反之，以 $\operatorname{skew}D F$ 为变量，分子中不取绝对值的线性泛函有界。由 Hahn–Banach 保范扩张到全部反对称矩阵场的 $L^{p'}$，再取对偶就给所需的 $B$。这里反对称矩阵上核范数的对偶仍是算子范数，因为对任意矩阵取反对称部分不增加算子范数和核范数。

若 $g=u+\mathrm i w$ 是荷一光滑有界函数且一、二阶导数有界，取
$F=u\nabla w-w\nabla u$，空间截断后代入。则
$$
            (\Omega y)\cdot F=|g|^2,\qquad
            \|\operatorname{skew}D F\|_*
                    =2|\nabla w\wedge\nabla u|
                    \le\|D g\|_{\rm HS}^2 .
$$
于是对三维临界自由 XY 的固定宏观过去薄盒，取 $X=s_D/\sqrt{X_R}$，在[旋转测试增长](rotation.md#边缘律下的必要增长)的前提下，使用[所有固定阶的梯度矩](gradient.md)，得到
$$
              \boxed{\quad
                    \mathcal A_p(P_H)\ge c_p n_*^2,\qquad
                              n_*=(H/\Gamma_R)^{2/3}.
                      \quad}                                       \tag{2}
$$
这要求每一个满足分部积分的代表都增长。不能通过另加无散度项消除增长。

## 两个直接的代表

在 XY 情形，$b=H/X_R$，由[两端分部积分](rotation.md#任意荷的精确恒等式)，
$$
               B(y)=\Omega((I+b M(b,y))\otimes I_2)
$$
满足 (1)。所以 (2) 直接给删链算子范数的必要下界。

从标准高斯开始按[确定性流 (1)](flow.md)运行，记 $J=D\Phi_{0,H}$。在零点可改用 $\sqrt s$ 为时间，速度有界光滑，初值无歧义。则
$$
                 B(\Phi_{0,H}(x))=J(x)\Omega J(x)^\top
$$
也是代表。事实上对标准高斯向量 $x$ 和光滑等变映射 $T$，有
$$
        \mathbb E[(\Omega T(x))\cdot F(T(x))]
           = \mathbb E[(DT\,\Omega\,DT^\top):D F(T(x))],
                                                                    \tag{3}
$$
冒号表示逐项乘积求和。先用等变性 $\Omega T=DT\,\Omega x$，再按 $x$ 分部积分，$T$ 的二阶导数与 $\Omega$ 收缩为零。映射可从任意多个平面组成的空间出发，此时两处 $\Omega$ 取各自维数。反对称性还给 $\|J\Omega J^\top\|_{\rm op}\le\|\bigwedge^2 J\|$，因为双线性形式在两单位向量上至多为经 $J^\top$ 变换后的平行四边形面积。

## 真实布朗历史的代表

在真实概率下令 $Y_s=sX+W_s$，$C_s=\operatorname{Cov}(X\mid Y_s)$。对每个 $u\in[0,H]$，沿该条历史解
$$
       J_{u,u}=I,\qquad \frac d{ds}J_{u,s}=C_s J_{u,s}
                                     \quad(u\le s\le H).
$$
注意系数是 $C_s$，是确定性流系数的两倍。则
$$
   \boxed{\qquad
        B(Y_H/\sqrt H)=\mathbb E\!\left[
              H^{-1}\int_0^H J_{u,H}\Omega J_{u,H}^\top\,du
                                 \ \bigg|\ Y_H\right]
         \quad}                                                     \tag{4}
$$
满足 (1)。

给出有限维逼近证明。设 $m(s,y)=\mathbb E[X\mid Y_s=y]$。由[创新过程](../posterior/prediction.md#后验估计)，$Y$ 在自身历史下可写成
$dY_s=m(s,Y_s)\,ds+d\widetilde W_s$，$\widetilde W$ 为标准布朗运动，$D_y m=C_s$。固定有限维有界先验时，$m$ 有界，对空间一致 Lipschitz，前两阶空间导数有界，显式指数积分也给时间连续性。取网格步长 $\delta=H/N$，用
$$
       y_{j+1}=y_j+\delta m(j\delta,y_j)+\sqrt\delta\, Z_j,
        \qquad y_0=0
$$
逼近，$Z_j$ 独立标准高斯。所得 $T=(y_N/\sqrt H)$ 是全部 $Z_j$ 的等变函数。对 $Z_j$ 的微分是 $\sqrt{\delta/H}$ 乘其后各步的 $I+\delta D_y m$ 有序乘积。由 (3)，这些矩阵对 $\Omega$ 的合同按 $j$ 相加即给近似公式。

把 $Z_j$ 实现为归一化的创新增量。由布朗路径在紧区间的一致连续性和漂移的 Lipschitz 界，网格值沿每条连续路径一致收敛到 $Y_s$，用离散 Gronwall 即可。微分矩阵乘积也一致收敛到上述线性方程的解，因为 $D_y m$ 在轨道的紧邻域上一致连续。乘积范数至多 $\exp(H\sup\|C_s\|)$，对固定体积有确定上界。故对 (3) 作支配收敛及 Riemann 求和，最后给定 $Y_H$ 即得 (4)。

## 真历史上两大特征值的检验

写 $\lambda_1(s),\lambda_2(s)$ 为 $s C_s$ 的最大两个特征值。由面积的对数导数，[确定性流中的面积估计](flow.md#流及其微分)在此去掉 $1/2$ 即可。由 (2)、(4) 和条件 Jensen，
$$
 \boxed{\quad
    c_p n_*^2\le
     \left\|\left\|H^{-1}\int_0^H J_{u,H}\Omega J_{u,H}^\top du
                                 \right\|_{\rm op}\right\|_{L^p}
       \le
     \left\|H^{-1}\int_0^H
                   \exp\left(\int_u^H(\lambda_1(s)+\lambda_2(s))
                                        \frac{ds}{s}\right)du
                                          \right\|_{L^p} .
       \quad}                                                       \tag{5}
$$
左边保留了同一时刻上的反对称方向以及各起始时刻之间的抵消。右边只测量两大特征值的时间积分。积分靠近零时 $\lambda_i(s)=O(s)$，对固定体积没有奇性。这里使用真实历史的矩，没有对全部外场求上确界。
