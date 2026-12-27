# 逐个坐标除掉主化后的整个重数

**研究推导，待复核。** 取基点 $Q$ 的[实零层正参照](../arrival/reference.md)，$h$ 为[整闭包](../transport/valuation.md)的生成元，$S=\{h=0\}$。以基点检测柱为原点，$p(z)\mathbf X=p(0)\mathbf X+z$。令 $F_z$ 为[检测柱中的中心漂移](../extended/homolog.md#归一到固定柱)，与[横向识别](match.md#在整条三次簇上取中心)中的漂移相同，由有限阶归一的唯一性。$F_0$ 是基点形式漂移。$f$ 为[解析替代 (1)](../transport/force.md#解析替代与相对配对)取近似阶一。$h$ 不恒为零。

## 输入和结论

按[实主化图](../arrival/resolve.md#在一份图内先到零层)在原点纤维附近取有限张坐标盒
$$
         h(\pi(s))=s^\alpha b(s),\qquad
             c\le |b(s)|\le C,\quad N=\max_{\rm 盒}|\alpha| .
$$
各 $\pi$ 为解析映射，$\alpha$ 为本盒的非负多重指标，$|\alpha|\ge1$。先取 $L=2N$。由[实零集的 Whitney 相容性及延拓](../extended/whitney.md#结论)，在 $z,z'\in S$ 充分近于基点时
$$
    \left\|[v^k]\big(F_{z'}(v)
                -[F_z]_{\le L}(z'-z+v)\big)\right\|
                \le C|z'-z|^{L+1-k},\qquad 0\le k\le L.             \tag{1}
$$
$[v^k]$ 取整项齐次多项式。下文只须两点在同一坐标超面的像上，右边也可用原像间距，保留相同幂。直接采用该文的 $C^{N,1}$ 延拓时，见末节，只用到第 $N$ 阶。

对 $x\to0$，如在该主化图上 $x=\pi(s)$，选 $\alpha_i>0$ 中 $|s_i|$ 最小的一项，令 $s^0$ 将其第 $i$ 项置零，$z=\pi(s^0)$。则
$$
 \boxed{\qquad |x-z|\le C|h(x)|^{1/N},\qquad
         [F_z]_{\le N}(x-z)=f(x)+o(1)|h(x)|.
        \qquad}                                                     \tag{2}
$$
实零层上直接取 $z=x$。因此[实际高阶一步 (2)](../extended/model.md#结论)以同一 $p(z)$ 作参照，若该文窗口假设成立、$x=(q_0-p(0))\mathbf X$，则
$$
 \boxed{\qquad (q_1-q_0)\mathbf X
                    =f(x)+o(1)|f(x)|+O(d^{\rho-\epsilon}).
        \qquad}                                                     \tag{3}
$$
不限制非磁荷。$d$ 是窗口的实际距离上盖，(3) 保留这份独立误差。它还没有把误差与漂移大小比较。

## 只沿超面作微分

只看 $\alpha_j>0$ 的超面 $D_j=\{s_j=0\}$。在它们的并上置
$$
  P_s(v)=[F_{\pi(s)}]_{\le L}(\pi(s+v)-\pi(s))-f(\pi(s+v)),\qquad
                c_\beta(s)=[v^\beta]P_s(v)
                   \quad(|\beta|\le L).
$$
$\pi$ 和 $f$ 可直接按各给定阶 Taylor 展开。沿每一张超面，$c_\beta$ 为 $C^{L-|\beta|}$，对切向的多重指标 $\gamma$ 有
$$
          \partial^\gamma c_\beta(s)
                     =\frac{(\beta+\gamma)!}{\beta!}
                                      c_{\beta+\gamma}(s).          \tag{4}
$$
确实由 (1) 先把 $s'$ 处的式子改用 $s$ 处的，误差在 $v^\beta$ 次为 $O(|s'-s|^{L+1-|\beta|})$。再把同一多项式及 $\pi,f$ 按 $s'-s+v$ 展开，余项同阶；各系数上盖由[固定阶中心图](../extended/homolog.md#在势投影坐标求解)给出。先取零次的连续性，沿单一坐标求导再归纳即得 (4)。同一交点上用的是同一份 $c_\beta$。

沿 $s+t e_j$，$h\circ\pi$ 至少有 $\alpha_j$ 阶零。按[横向有限弧 (1)](match.md#结论)，在 $D_j$ 上
$$
                      c_{l e_j}(s)=0\quad(0\le l<\alpha_j).        \tag{5}
$$
其中 $l=0$ 用驻定性即可，$f$ 本身属于 $(h)$。即使交点处整条弧落在零集，也应用同一有限阶式。因此在 $D_i$ 上取任一 $0\le k\le N$，对 $j\ne i$、$\alpha_j>0$，有
$$
      \partial_j^l c_{k e_i}=0
                     \quad\text{于 }D_i\cap D_j,\quad l<\alpha_j .
$$
这是先在 $D_j$ 上对 (5) 作 $k$ 次切向的 $i$ 导数，再用两次 (4)。它控制**所有**所需的混合系数。

## 同时保留其余坐标的幂

在 $D_i$ 上逐个取一元 Taylor 积分余项，得
$$
            c_{k e_i}(s^0)=
                      \prod_{j\ne i}s_j^{\alpha_j}\,a_{ik}(s^0)
                     \qquad (\alpha_i\le k\le N),                  \tag{6}
$$
其中 $a_{ik}$ 连续有界。具体地在每个 $j\ne i$ 且 $\alpha_j>0$ 的变量作 $\alpha_j$ 次导数，积分点各为 $\theta_j s_j$，权 $(1-\theta_j)^{\alpha_j-1}/(\alpha_j-1)!$。已作的导数仍是其余超面的切向导数，所以那些面上的零初值保留。所需总次数至多 $k+|\alpha|-\alpha_i\le L$。

首项还满足 $a_{i,\alpha_i}(s^0)\to0$ 当 $s\to a\in\pi^{-1}(0)$、$s_i\to0$。确实 $a_i=0$。在 $a$ 处把其它非零坐标看作单位，写 $\alpha'$ 为仅留 $a_j=0$ 的幂的指标。在 $D_i$ 上先把那些单位除去，(6) 的商在该点由 $c_{\alpha'}(a)$ 除以单位给出，见 (4)。由于 $\pi(a)=0$，这里的 Taylor 多项式就是 $F_0-f$ 在原点与 $\pi(a+v)$ 作形式复合。由[解析替代的形式误差](../transport/force.md#只近似配对后的系数)，$F_0-f\in\mathfrak m(h)$。代入后每项均有 $v^{\alpha'}$ 且多一个零常数因子，所以 $c_{\alpha'}(a)=0$。不曾在 $\pi(s^0)\ne0$ 时把原点的形式式平移过去。

按 $s_i$ 展到 $N$ 次，由 (5)–(6)
$$
      [F_z]_{\le N}(x-z)-f(x)
          =s^\alpha\left(a_{i,\alpha_i}(s^0)+O(|s_i|)\right)
                                      +O(|s_i|^{N+1}).
$$
末项可用有限阶系数的共同上盖及 $\pi,f$ 的解析性。由于 $|s_i|^N\le C |h(x)|$，可得 (2)，紧纤维上逐子列取同一盒和同一 $i$ 即给共同小量。由 $|f|\asymp|h|$ 且 $|x-z|^{N+1}=o(|h(x)|)$ 得 (3)。

## 已有延拓时只需最高总次数

取[Whitney 延拓](../extended/whitney.md#返回柱及延拓) $\widetilde F=F^{(N)}$，其在 $S$ 上到第 $N$ 阶的 Taylor 多项式就是 $F_z$。直接在整盒对 $(\widetilde F-f)\circ\pi$ 用 (5)。逐个变量作上述一元积分，至多 $|\alpha|\le N$ 次，得到 $s^\alpha$ 乘连续商。该商在纤维上的值仍由 $c_{\alpha'}(a)=0$ 给出。再用 $\widetilde F(x)-[F_z]_{\le N}(x-z)=o(|x-z|^N)$ 即得 (2)。前面的无延拓版本只用同一张超面内的法向系数可微，所需次数增加到 $2N$。
