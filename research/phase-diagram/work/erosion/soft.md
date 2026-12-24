# 不删点的稀疏降耦合

研究推导，待复核。把[删点极小化](price.md)换成连续半径，得到一种没有断边的布局。可使所有剩余行和仍有相同尺度的上界。温度平均后，哪怕只降低一点点的半径也要计入的受损点比例仍然很小。

## 有限图

有限图的非负强度为 $J_{uv}=\beta K_{uv}$，行和至多 $L$。取 $s_v\in(0,1]$，在 $J_{uv}\sqrt{s_us_v}$ 上记角点积为 $G^s_{uv}$，令
$$
       X_j(s)=\sum_v\sqrt{s_j s_v}\,G^s_{jv},\qquad
       U_\beta(s)=\sum_j X_j(s).
$$
选 $0\le a<1$，
$$
 \phi_a(t)=\begin{cases}
       (t^{-a}-1)/a,&a>0,\\
       -\log t,&a=0 .
     \end{cases}
$$
取任意 $\lambda>0$，令 $s$ 是下列极小问题的一组解，
$$
      |V| f(\beta,\lambda)=
       \min_{s\in(0,1]^V}\{U_\beta(s)+\lambda\sum_v\phi_a(s_v)\}.
                                                                        \tag{1}
$$
由于代价在零端发散，解存在且无零坐标。对每个根都有
$$
      \boxed{\qquad
         X_j(s)^2\le \frac{2\lambda}{1-a}\,
                    s_j\sum_v s_v^{-a}(G^s_{jv})^2 .
           \qquad}                                                   \tag{2}
$$
并且设 $X_* = \max_j X_j(s)$，则
$$
      \boxed{\quad
         s_j\ge \min\left(1,
                   \left[\frac{\lambda}{C_L(1+X_*)^2}\right]^{1/(1+a)}
                     \right).
           \quad}                                                     \tag{3}
$$

为证 (2)，在当前图上取零场闭迹，从零到 $h\sqrt{s_v}$ 的场增压，比较二次项。依[删点版 (2)](price.md#有限图与单点行和)的证明，但保留连续的剩余平方比例 $t_v$，有
$$
        X_j(s)^2\le2s_j\mathbb E_j[U_\beta(s)-U_\beta(st)] .
$$
命中 $v\ne j$ 的概率是 $(G^s_{jv})^2$，命中后 $t_v$ 均匀于 $[0,1]$，见[单点最后配对](../../../ising-to-o-n/work/xy-threshold/erasure/pairing.md#命中与该点耗时)。根处也均匀。确实把根的指定两端暂接为一个指定段，在根最后配对时该段所在置换圈的长度在 $1,\ldots,d$ 上均匀，其中 $d$ 是根处所有配对段数，包括指定端头。对每个圈长再用相同的 Dirichlet 段权，就得均匀分布。这也包括只有根指定段的情况。由
$$
       \phi_a(s_v t_v)-\phi_a(s_v)=s_v^{-a}\phi_a(t_v),
        \qquad\int_0^1\phi_a(t)\,dt=\frac1{1-a}
$$
和 (1) 即得 (2)。

记 $b_j=s_j\partial_{s_j} U_\beta(s)$。极小条件给出
$$
             b_j=\lambda s_j^{-a}\quad(s_j<1),\qquad
             b_j\le\lambda\quad(s_j=1),\qquad
             \sum_j b_j= U_\beta+\beta\partial_\beta U_\beta.
                                                                        \tag{4}
$$
最后一个导数保持 $s$ 固定。为证 (3)，先用删去单点的 [Simon–Lieb 估计](../../../ising-to-o-n/work/infrared/sharpness/extension.md)，对 $v\ne j$ 有
$$
           G^s_{jv}\le \sum_{w\sim j}
                        J_{jw}\sqrt{s_js_w}\,G^s_{wv}.
$$
也可通过在 $j$ 对 $\sin(\theta_j-\theta_v)$ 分部得到带系数 $1/2$ 的界，舍去 $\langle\cos(2\theta_j-\theta_w-\theta_v)\rangle\ge0$ 即可。故 $X_j\le s_j(1+L X_*)$。按[带权方差的一阶导数](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)，或对 $b_j$ 逐项用两腿配对上界，
$$
       0\le b_j\le X_j+C\sum_{w\sim j}J_{jw}X_j X_w
                     \le C_L s_j(1+X_*)^2 .
$$
在受损点应用 (4) 即得 (3)。

## 三维剩余行和

以下在三维单位边权的有限诱导图，$\beta$ 取[删点版条件 (3)](price.md#三维无序区的密度)成立的紧温带，$d_n,a_n,D_n$ 一律用温带上端全格自由点积计算。令 $R=2^n$，$R^3\le\lambda\le8R^3$。则
$$
      \boxed{\qquad
          X_*\le C R^2 a_n,\qquad
          f(\beta,R^3)\le C R^2 D_n,\qquad
          \min_j s_j\ge c (1+R a_n^2)^{-1/(1+a)} .
         \qquad}                                                    \tag{5}
$$
常数可依赖 $a$ 和温带，但与盒大小无关。

(2) 中的负幂可以消去。对 $v\ne j$ 在 $v$ 分部，一次用粗界 $G^s_{jv}\le C\sqrt{s_v}G(j-v)$，第二次保留相邻点的半径和实际读数，得
$$
 s_j s_v^{-a}(G^s_{jv})^2
      \le C G(j-v)\sum_{w\sim v}\sqrt{s_j s_w}\,G^s_{jw}.
$$
这里 $G$ 是温带上端的全格核，移动一格用[三角乘积](../../../ising-to-o-n/work/infrared/charged.md#条件下界)和单边下界。粗界的平方对近处项还给出 $C G(j-v)^2$ 的上界。根项 $s_j^{1-a}\le1$。所以
$$
             X_j^2\le C\lambda(R a_n^2+R^{-1} d_n X_j).
$$
解二次式得第一项。关于 $\lambda$ 的包络积分同[删点版](price.md#三维无序区的密度)，即对 $-\partial_\lambda(f/\lambda)$ 用极小点的 $U_\beta/(|V|\lambda^2)$，再从 $R^3$ 积到无穷。此处 $f$ 为凹函数，任一极小点给出的斜率都是超梯度，所以在可微点公式成立。最后用 (3) 得第三项。

## 所有受损点的密度

令 $\lambda=R^3$，$I=[u,v]$ 为上述温带。在每个固定有限图上有
$$
  \boxed{\quad
     \int_I \frac{1}{|V|}\sum_{j:s_j<1} s_j^{-a}\,d\beta
                     \le C D_n/R .
       \quad}                                                       \tag{6}
$$
这里可取任一可测选择，或在左侧改取所有极小点的上确界后用相同上界。事实上 $f$ 随 $\beta$ 不减且在 $I$ 上 Lipschitz。对任一可微点，固定该处的任一组极小解，$f$ 与保持该解不动的归一化目标值相切，故其导数为 $|V|^{-1}\partial_\beta U_\beta(s)$。代入 (4)，左侧乘 $R^3$ 后至多
$$
             \int_I [f(\beta,R^3)+\beta\partial_\beta f(\beta,R^3)]d\beta
                    \le v f(v,R^3).
$$
再由 (5) 得证。可测性也可先用连续函数递增逼近 $\mathbf1_{s<1}$，每个近似量在极小解集上的最大值上半连续。

特别地，对每个 $n$ 任意选定一张有限诱导图，则几乎每个 $\beta\in I$ 处，沿该图列取任意极小解，
$$
       \sum_n \frac{2^n}{|V_n|}
             \sum_{j:s_j<1} s_j^{-a}<\infty .
$$
这是因为 $\sum D_n<\infty$。在上述图上没有真正断开的键，但这一步并未把最低半径提高到与 $n$ 无关的正常数。
