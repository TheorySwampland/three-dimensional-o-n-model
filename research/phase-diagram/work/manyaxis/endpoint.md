# 两份互补记录之间的单调比较可只转动一份平面场

**研究推导，待复核。** 取[互补高斯报告的终端](uncouple.md)和[只剩一份迹有界记录的两端](omit.md#若发生隔离)。$x,y,r$ 是两个指定平面及 $d=N-4$ 根互补轴上的平方长度。固定互补径向惩罚 $-c_i r_i$，$c_i\ge0$，场 $h_i\cdot u_i$ 的长度记作 $b_i$。$x,y$ 的概率 $\lambda_b$ 只读 $b$，各处场方向可不同。

## 同一对上下端

任取两列 $b,b'\ge0$，令
$$
      \bar b_i=\max(b_i,b_i'),\quad
      a_i=|b_i^2-(b_i')^2|,\qquad
                 H_i=C_N(\sqrt{a_i}+a_i).
$$
记 $\lambda_{\bar b,H}^X$ 为在 $\bar b$ 的终端律上，另给第一平面的一根轴 $X$ 加 $H$ 场。上标 $Y$ 表改到第二平面一根轴。$C_N$ 足够大时，对 $x$ 的通常乘积序有
$$
      \boxed{\quad
        \lambda_{\bar b,H}^Y\preceq\lambda_b,\ \lambda_{b'}
                         \preceq\lambda_{\bar b,H}^X .
          \quad}                                                   \tag{1}
$$
不要求新的场长度有全图统一上界。允许第一组坐标中任意一些位置的场变大，其余变小。

证明先以 $\lambda_b$ 为参考，用[累计函数坐标](uncouple.md#用单点累计函数换元) $(x,z)$，它有格条件。相对密度中的互补项对数为
$$
    \sum_i \ell_i(r_i),\qquad
       \ell_i(r)=\log\Phi_d(\bar b_i\sqrt r)-\log\Phi_d(b_i\sqrt r).
$$
由成对纯虚零点乘积，$0\le\ell_i'(r)\le a_i/(2d)$。事实上每一对零点给
$\bar b_i^2/(\alpha+\bar b_i^2r)-b_i^2/(\alpha+b_i^2r)$，差非负且在零点最大。$d=1$ 时仍用 $\cosh$。由换元公式，
$$
         -1\le \partial_{x_i} r_i\le0,\quad
          \partial_{z_i}r_i>0,\qquad y_i=1-x_i-r_i .
$$
固定第一平面长度后，加 $X$ 场所增的角配分对数记作 $P_H(x)$，则
$$
          \partial_{x_i}P_H(x)
                 \ge \frac{H_i}{2\sqrt{x_i}}\,
                           m_2(H_i\sqrt{x_i})
                 \ge c\min(H_i^2,H_i).
$$
首步是[圆周的场比导数](../allowance/turn.md#两个方向的场)，忽略各角边均值的非负增量。$m_2$ 为单圆周磁化函数。于是 $\sum_i\ell_i(r_i)+P_H(x)$ 随 $(x,z)$ 不减。若改为 $P_H(y)$，则同一个和随 $(x,z)$ 不增，因为 $y$ 关于两者都不增，且 $y_{z_i}=-r_{z_i}$。对参考律用一次正关联，即得两端与 $\lambda_b$ 的比较。以 $\lambda_{b'}$ 自己的累计函数重做一次即得 (1)。

## 超额的两端费用

设 $\max_i\sum_j J_{ij}\le B$，取观察点集 $S$。对 $\lambda_{\bar b,H}^X$ 抽得的 $x$，写 $m_i(x,H)$ 为按边强 $J_{ij}\sqrt{x_i x_j}$、场长 $H_i\sqrt{x_i}$ 的圆周模型中，位置 $i$ 的**单位方向**均值。则有 $\lambda_b,\lambda_{b'}$ 的一份耦合，使
$$
   \sum_{i\in S}\left(\tfrac12\log x_i-
                                \tfrac12\log x_i'-\delta\right)_+
        \le \sum_{i\in S}
                 \left[C\left(H_i+\sum_j J_{ij}m_j(x^*,H)\right)
                                                        -\delta\right]_+ ,
                                                                    \tag{2}
$$
其中 $x^*$ 的律为 $\lambda_{\bar b,H}^X$。反向可另选耦合。此处 $C$ 为数值常数。

确实两端 $\bar b$ 的场及惩罚都只在互补轴中，沿 $X,Y$ 的共同转动不变。按[平面场转动](../allowance/turn.md#两个方向的场)，把附加的 $H$ 从 $X$ 转到 $Y$，在每个位置 $x_i+y_i$ 固定。两块角条件独立，速度为 $\dot x_i=-2 E[X_i\mid x,y]E[Y_i\mid x,y]$，所以 $x$ 逐点下降。给定表后的均值公式在有限图上光滑，因按角展开后各长度均只有偶幂，端点的速度含 $x_i y_i$ 因子。真实旋转给连续性方程，沿速度积分即推送相应律。第一平面的单位方向均值除以 $\sqrt{x_i}$ 至多为 $H_i+\sum_j J_{ij}m_j(x,H)$，用[首步估计 (3)](../allowance/turn.md#两个方向的场)即可。沿路径第一平面所有长度与场都不增，单位方向均值因此可取起点值。第二平面实际均值至多一。积分 $\log x_i/2$ 的速度，再与 (1) 粘合即得 (2)。

## 同一比较的微分式

若 $f=f(x)$ 递增光滑有界，在任一终端表的概率下记
$$
       A_i=\operatorname{Cov}(f,x_i-y_i),\qquad
       K^P_{ij}=E[X_iX_j\mid x,y],\quad K^Q_{ij}=E[Y_iY_j\mid x,y].
$$
则
$$
    \boxed{\qquad
        \left|\partial_{b_i^2}\lambda_b f\right|
               \le \frac{A_i}{2d},\qquad
       A_i=4 E\sum_j K^P_{ij} K^Q_{ij}\,\partial_{x_j}f
                   \ \ge0 .
             \qquad}                                               \tag{3}
$$
第一式由
$g_i(r)=\partial_{b_i^2}\log\Phi_d(b_i\sqrt r)$
满足 $0\le g_i'(r)\le1/(2d)$。在累计坐标上，$(x_i-y_i)/(2d)\pm g_i(r_i)$ 同为递增，用正关联即可。第二式在两轴间转动，对 $X_iY_i f$ 分部，$E[X_i^2-Y_i^2\mid x,y]=(x_i-y_i)/2$。微分式可对不同的 $i$ 同时取任意有号权。

## 迹有界的两端所需达到的磁化

取[预备记录](omit.md#若发生隔离)中的 $H^\pm$，其长度列作为 $b,b'$。假设两事件之间的 $\delta$ 费用逐对大于 $R$。若在给定终端记录后两事件各自的概率都不低于 $1-\tau$，则右侧 (2) 大于 $R$ 的概率至少为 $1-2\tau$。若只知道是[隔离事件](star.md)内部与外部的两端，可改用下述平滑式。

具体地，对只读 $S$ 的递增 $f$，若在 $\ell_i=\log x_i/2$ 上有 $\|\nabla f\|_1\le 1/\delta$、$\|\nabla f\|_\infty\le1/R$，则任意 $\eta>0$ 满足
$$
  |\lambda_b f-\lambda_{b'} f|
       \le \eta/\delta+
             R^{-1} E\sum_{i\in S}
                \left[C\left(H_i+\sum_j J_{ij} m_j(x^*,H)\right)
                                                        -\eta\right]_+ .
$$
由 (2) 的逐点上界，将不超过 $\eta$ 的共同偏差先按一范数，再将余项按无穷范数付费。这里 $\bar b$ 是两份真实报告的逐点较大值，新增的场也由两份报告共同决定。即使原有终端表都在典型集里，仍需另证这个改权后的圆周模型没有大量磁化热点。
