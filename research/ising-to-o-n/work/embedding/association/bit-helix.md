# 螺旋报告产生非零的恒定角流

采用[交错二值报告](bit.md)及[角流](bit-current.md)，取恒定误报率 $\epsilon\in[0,10^{-10}]$，$0<\beta\le13/25$。记 $\kappa\in\{-1,1\}^3$，在点 $x$ 取报告半圆的中心为
$$
             a_x^*=\tfrac\pi2\,\kappa\cdot x\pmod {2\pi}.
$$
这确实是一份允许的报告 $y$，因为偶点半圆朝向 $\pm X$，奇点半圆朝向 $\pm Y$。则有
$$
 \boxed{\qquad
    J_{x,x+e_a}(y)=\beta\,v\,\kappa_a,\qquad v>0.004\ ,
        \qquad}                                                      \tag{1}
$$
其中 $e_a$ 表示第 $a$ 根正格轴，$v$ 与 $x,a,\kappa$ 无关。故这八份确定报告的恒定流张成三个空间方向。证明利用删去一点后的热浴传播和一个单点积分界。

## 删点热浴与边缘最大相关

对任意确定报告的后验 $P_y$，相邻两个自旋的**边缘分布**满足
$$
  |\operatorname{Cov}_{P_y}(f_i,g_j)|
    \le 0.36\,\sqrt{\operatorname{Var}_{P_y}f_i
                               \operatorname{Var}_{P_y}g_j}
      \quad(i\sim j)                                                 \tag{2}
$$
对所有分别只用这一对中一个点的实平方可积函数成立。这里删去了对其余自旋的条件。

先用有限盒和任意固定外边界，记 $Q_k$ 为恒等减去给定其它点的条件期望，$B_{kl}=0.166\,\mathbf1_{\{k\sim l\}}$。固定 $i$，只让其余点更新，令
$$
             F_s=\exp\Big(-s\sum_{k\ne i}Q_k\Big)g_j,\qquad
             d_k(s)=\|Q_k F_s\|_2  .
$$
由[两点投影不等式 (5)](bit.md#从单边估计到任意边界)，几乎处处有
$$
  d_i'(s)\le\sum_{k\ne i}B_{ik}d_k(s),\qquad
  d_l'(s)\le -d_l(s)+\sum_{k\ne i}B_{lk}d_k(s)
                     \quad(l\ne i).
$$
初值除第 $j$ 点外皆为零。$F_s$ 在二范数下趋于 $\mathbb E[g_j\mid s_i]$，因为条件在 $s_i$ 后其余点的联合律与乘积先验等价。积分得
$$
 \|Q_i\mathbb E[g_j\mid s_i]\|_2
    \le \big[B_{i,\bar i}(I-B_{\bar i,\bar i})^{-1}\big]_j
                                  \|Q_j g_j\|_2,                     \tag{3}
$$
其中 $\bar i$ 表示删去 $i$ 后的点集。

(3) 中的系数是从 $j$ 出发首次到达 $i$ 的路径和，每步乘 $0.166$。扩大为全格，记 $G=(I-B)^{-1}$ 为相应全格核。最近邻首次到达之和由对称性为
$$
      h_*=\frac{G_{ij}}{G_{ii}}
          =\frac{1-1/G_{ii}}{6\cdot0.166}<0.36 .
$$
这里 $G_{ii}$ 至多为简单随机游走的总返回和，小于 $1.504+1.82/\sqrt{1200}<1.557$，见[温度范围](bit.md#温度范围和后验模型)。

在两单点的中心化空间之间取条件期望算子的最大奇异值 $\rho$。该算子紧，因二点边缘相对于两单点边缘乘积的密度有界。若 $\rho>0$，取对应的单位奇异函数 $f_i,g_j$。则 $\mathbb E[g_j\mid s_i]=\rho f_i$，反向亦然。用 (3) 并交换 $i,j$ 再用一次，得
$$
   \rho\|Q_i f_i\|_2\le h_*\|Q_jg_j\|_2,\qquad
   \rho\|Q_jg_j\|_2\le h_*\|Q_i f_i\|_2 .
$$
两范数均非零，由与乘积先验等价及单位中心化可知。因此 $\rho\le h_*$。送盒趋于全格，先取有界函数，再截断即得 (2)。

## 半圆场的一次下界

在右半圆均匀先验上用 $e^{u\cos\theta+w\sin\theta}$ 倾斜，记 $\cos\theta$ 的均值为 $M(u,w)$。有
$$
 \boxed{\qquad
        M(u,w)>0.519+0.08u
          \quad (|u|\le3.12,\ |w|\le1.56).
 \qquad}                                                             \tag{4}
$$
先在给定 $\cos\theta$ 下求和，额外权为 $\cosh(w\sqrt{1-\cos^2\theta})$。增大 $|w|$ 使均值不增，因为新旧权的比随 $\cos\theta$ 递减。故只验 $w=1.56$。沿 $u$ 方向，$0\le\partial_u M\le1/4$ 是方差界，故 $M-0.08u$ 的 Lipschitz 常数至多 $0.17$。在间隔 $1/50$ 的格点上，其值均大于 $0.521$。以下命令在本目录用[半圆积分的区间代码](bit.py)检验这 $313$ 项，积分误差详见[有限证书](bit.md#精确半圆上的有限证书)。检验已通过。

```sh
uv run --with python-flint python -B - <<'PY'
from bit import grid_moment
count = 0
for i, j, raw in grid_moment():
    if j == 78:
        assert 10000 * raw[1, 0] > (5210 + 16*i) * raw[0, 0]
        count += 1
assert count == 313
PY
```

到最近格点最多再付出 $0.0017$，得到 (4)。

## 恒定流的方向

置 $\delta_x=\alpha_x-a_x^*$，$c_x=\cos\delta_x$，$t_x=\sin\delta_x$。先验在 $\delta$ 坐标中各点相同，有概率 $1-\epsilon/2$ 取右半圆、$\epsilon/2$ 取左半圆，边指数为
$$
      \beta\kappa_a\sin(\delta_x-\delta_{x+e_a}).
$$
由后验唯一性，$\delta$ 律平移不变，且在 $\delta_x\mapsto-\delta_{-x}$ 下不变，故 $P_y t_x=0$。坐标反射可以独立改变 $\kappa$ 的符号，取全正以后再用坐标置换即可交换任何两条格轴。

给定邻点时，在 $x$ 的场为
$$
 u_x=\beta\sum_a\kappa_a(t_{x-e_a}-t_{x+e_a}),\qquad
 w_x=\beta\sum_a\kappa_a(c_{x+e_a}-c_{x-e_a}).
$$
恒有 $|u_x|\le3.12$，且 $P_y u_x=0$。若邻点全在本身报告的半圆内，便有 $|w_x|\le3\beta\le1.56$。任一点在报告半圆外的条件概率至多为
$\epsilon e^{12\beta}/(2-\epsilon)<3\cdot 10^{-8}$。所以 (4) 给出
$$
             m=P_y c_x>0.518 .
$$
确实六个邻点的例外概率合计至多 $18\cdot10^{-8}$，本点改成所报半圆的均值误差至多 $6\cdot10^{-8}$，例外时用误差二即可。

现在对邻点 $z=x+e_a$，
$$
 \begin{aligned}
 v=P_y\cos(\delta_z-\delta_x)
    &=m^2+\operatorname{Cov}_{P_y}(c_z,c_x)
                    +\operatorname{Cov}_{P_y}(t_z,t_x)\\
    &\ge m^2-0.36(1-m^2)>0.004 ,
 \end{aligned}
$$
用了 (2) 和平移不变性。因 $\sin(\alpha_z-\alpha_x)=\kappa_a\cos(\delta_z-\delta_x)$，这正是 (1)。
