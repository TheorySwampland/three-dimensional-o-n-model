# 平移二进划分后，小亏损区间的两种费用

**研究推导，待复核。** 采用[整段二荷传递](interval.md)的三维最近邻、固定有限 $N\ge2$ 和[偶周期磁化率端点](../../continuity/endpoint.md)。本页控制初始内窗与各中间壳的配对亏损。所需输入分别为[单层三腿反射](../arrival/triple.md)和[二元行列式估计](../plateau/pencil.md)。划分随机性只是一个有限平均，不改变模型。

## 结论

沿用 $L=-\Delta_{\rm lat}$，$w_j=L[\chi(\cdot/2^j)]$ 的紧支势，$\chi=1/2$ 于单位球、半径二以外为零。另取[单桥前缀](../reconnect/prefix.md)的非负径向壳 $h_j(i)=2^{-2j}f(i/2^j)$，对应连续牛顿位势也在内球等于 $1/2$，这里牛顿基本解为 $1/(4\pi|x|)$。对非负概率 $p$ 用
$$
 S_p(F,H)=V(p,F)V(p,H)-\tfrac12\langle z_p^2\bar z_F\bar z_H\rangle,
             \qquad \|F\|_p^2=S_p(F,F),
$$
本页的下标 $p$ 始终是概率窗。该型半正定。

存在固定的可和非负列 $\nu_j$，使下列结论同时成立。设 $a<b$ 充分大，$p$ 支在 $Q_{2^a/1000}$，并满足 $\max p_i\le C_* 2^{-3a}$。固定 $M>0$，记
$$
       n=b-a,\qquad l=\log(2+n),\qquad m=\sum_{a\le j\le b}\nu_j+(2+n)^{-M}.
$$
则
$$
 \boxed{\qquad
      V_*:=\max_{a\le j\le b}
                   \big(\|h_j\|_p^2+\|w_j\|_p^2\big)
                    \ \lesssim\ \sqrt l\,m+l^4m^2 .
         \qquad}                                                     \tag{1}
$$
常数可依赖 $C_*,M$。亦可不加负幂余量，改取 $l=\log(2+b)$ 并在 $\nu_j$ 中加入 $j^{-2}$。这里不要求两点振幅有正下界、磁极限为 Wick，或二荷纪录。将 (1) 与[普通的区间上界](interval.md#结论)取小即可。当 $\sqrt l\,m$ 和 $l^4m^2$ 都远小于 $l^2m$ 时可节省对数。对单个常数量级的跌落，尚无改进。

## 相邻增量和短段

记 $\eta_j^2=d_{2^j}+e_{2^j}^2$，对几何常数作固定放宽，如[单层反射](../arrival/triple.md#结论)。$\mu_j$ 取[整段传递的可和列](interval.md#两个输入)，亦可扩大。选
$$
                 \nu_j=\mu_j+\sum_{k\ge0}2^{-k}
                          (\eta_{j+k}^2+2^{-2(j+k)}) .
$$
由[体积窗亏损](window.md)，$\|w_a\|_p^2+\|h_a\|_p^2\lesssim \nu_a$，因为把 $p$ 乘 $2^{a/2}$、把终点窗除以此数以后都是体积窗。还有
$$
               \|h_j-w_j\|_p^2\lesssim\nu_j\qquad (j\ge a).           \tag{2}
$$
确实令 $R=2^j,\ H=(4\pi|\cdot|)^{-1}*f$。势 $(H-\chi)(\cdot/R)$ 在半径 $0.9R$ 内为零，按半径 $2^{j+k}$ 分到各个紧环带上，母窗光滑界至多 $C_m2^{-k}$，因 $H$ 在远处是常数除以半径。先分割再作格点 Laplace，每块半范数由[同尺度双 Laplace (5)](../arrival/side.md#覆盖整个环带)至多 $C2^{-k}\eta_{j+k}$，环带的固定比例可用缩放母窗调整。$L[H(\cdot/R)]-h_j$ 在这一环带每点至多 $C R 2^{-5(j+k)}$，用 $V(p,|F|)$ 上控误差窗 $F$ 的半范数，合计 $O(R^{-2})$。最后的上控由取绝对值和同号逐次比较给出，也保证无穷分块的收敛。平方即得 (2)。

仍写 $X_{[s,t)}=w_t-w_s$，$x_I=\|X_I\|_p$，$\mu(I)=\sum_{i\in I}\mu_i$。先证任意非空子段
$$
                  x_I^2\lesssim\sqrt{|I|}\,\mu(I).                  \tag{3}
$$
这里 $|I|$ 是整数个数。写 $\delta_i=w_{i+1}-w_i$。固定 $i$ 先与 $j>i$ 的全部增量相加后再估计。紧随其后的固定多项用 $x_{[i,i+1)}\lesssim\sqrt{\mu_i}$ 和 Cauchy。对其余项，取 $J$ 为剩余的单段。由[三腿单层反射 (1)](../arrival/triple.md#结论)，
$$
            |S_p(\delta_i,X_J)|\lesssim\sqrt{\mu_i\mu(J)} .          \tag{4}
$$
具体地，$Y=z_p^2\bar z_{\delta_i}-2V(p,\delta_i)z_p$ 在六个坐标方向距原点 $r\ge C 2^i$ 的反射范数至多 $C\eta_i/\sqrt r$。扣去的项直接用 $|V(p,\delta_i)|\lesssim e_{2^i}$。在[通量比较的证明](../reconnect/flux.md#证明)中以此 $Y$ 作近簇、取 $B=C\eta_i$ 即得 (4)，因为 $\langle Y\bar z_{X_J}\rangle=-2S_p(\delta_i,X_J)$。求和后用 $\sum_{i\in I}\sqrt{\mu_i}\le\sqrt{|I|\mu(I)}$ 得 (3)。

## 远段交叉项

对 $I=[s,t)$ 及 $J=[c,d)$，若 $g=c-t$ 大于固定常数，则
$$
       |S_p(X_I,X_J)|\lesssim
               \left(V_*^{1/4}x_I+2^{-g/4}\right)\sqrt{\mu(J)} .     \tag{5}
$$
在[三阶型的远反射 (3)](../plateau/pencil.md#三阶型与目标)中，取 $\delta=X_I,\ u=3\cdot 2^t,\ D=2^{c-2}$。有 $\|\delta\|_1\lesssim u,\ V(p,|\delta|)\lesssim1$。按该文 (2)，
$$
                   0\le T_p(\delta,\delta,h_{c-2})
                                  \lesssim x_I^2 V_*^{1/2}.
$$
故在六张距原点 $D/2$ 的面上，$Y=z_p^2\bar z_\delta-2V(p,\delta)z_p$ 的反射平方至多
$C D^{-1}(V_*^{1/2}x_I^2+2^{-g/2})$。用[远面衰减](../../continuity/prediction.md#结论)传到更远的面，再作与 (4) 相同的通量比较即可。这里三阶型只在一个半径使用。

## 每一层随机平移但保持嵌套

给 $[a,b)$ 中的任意子段 $K$。取 $g$ 为不小于 $C_0 l$ 的最小整数，令 $2^k$ 为不小于 $g$ 的最小二次幂，$2^h$ 为不小于 $\max(4n,2^k)$ 的最小二次幂。$C_0$ 足够大。若 $2^k\ge n$，(3) 直接给 $x_K^2\lesssim\sqrt l\,m$。以下取 $2^k<n$。

取一个在 $0,\ldots,2^h-1$ 均匀的整数 $U$，在每一级 $k\le j\le h$ 用全部区间
$$
          [U+t2^j,U+(t+1)2^j)\quad(t\in\mathbb Z)
$$
与 $K$ 相交，保留非空部分组成 $\mathcal P_j$。各层用**同一个**平移。设
$$
         B^2=\max_{k\le j\le h}\mathbb E_U
                       \sum_{I\in\mathcal P_j}x_I^2 .
$$
初层上界为 $C\sqrt g\,m$，由 (3)。末层至多两段，故 $x_K^2\le 2B^2$。

从第 $j$ 层到第 $j+1$ 层，考虑每一对要合并的非空子段 $I,J$。从 $I$ 右端起截出最后 $g$ 项为 $G$，$I$ 不够长时取全段。$I'=I\setminus G$ 若非空，恰与 $J$ 空开 $g$ 项。因而
$$
 |S_p(X_I,X_J)|
      \lesssim\left[V_*^{1/4}(x_I+x_G)+2^{-g/4}\right]
                                       \sqrt{\mu(J)}+x_G x_J .      \tag{6}
$$
由格点二点上界及窗归一，$V_*\lesssim1$。在此层对所有配对求和时，任一给定整数属于某个 $G$ 的概率至多 $g/2^j$，因为它后面 $g$ 步内必须有一级网格的切点。因此
$$
        \mathbb E_U\sum_G x_G^2
            \lesssim \sqrt g\,\mathbb E_U\sum_G\mu(G)
            \le C\sqrt g\,g\,2^{-j}m .                              \tag{7}
$$
对 (6) 在全部配对和 $U$ 上 Cauchy，再在 $j$ 上相加。由 (7) 以及 $\sum_{j\ge k}(g2^{-j})^{1/2}\lesssim1$，
$$
 B^2\lesssim \sqrt g\,m+
        B\sqrt m\big(l V_*^{1/4}+g^{1/4}\big)
                      + l\,2^{-g/4}\sqrt{n m}.
$$
这里 $V_*^{1/4} x_G$ 的贡献至多 $C V_*^{1/4}g^{1/4}m$，并入首项。因为 $m\ge(2+n)^{-M}$，按 $M$ 取 $C_0$ 足够大即可吸收末项。使用另一选择时，$m\ge b^{-2}$ 也足够。故
$$
              x_K^2\lesssim_M m\left(\sqrt l+l^2 V_*^{1/2}\right).
$$
对所有 $K=[a,t)$ 取这个界，结合 (2) 和起始方差上界得到
$$
                   V_*\lesssim m(\sqrt l+l^2 V_*^{1/2}).
$$
用 Young 吸收含 $V_*$ 的一项即得 (1)。在 $m$ 不另加余量而 $l$ 只看相对步数的情形，这个证明尚不能消去 (5) 的加性项。
