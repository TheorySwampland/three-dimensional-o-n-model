# 普通磁二点在三维红外单位下消失

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送偶周期热力学极限。记
$$
            z_x=s_x^1+\mathrm i s_x^2,\qquad
            g_R=\langle z_0\bar z_{R e_1}\rangle,\qquad
            b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle .
$$

## 结论

有
$$
                   \boxed{\displaystyle\lim_{R\to\infty} Rg_R=0 .} \tag{1}
$$
特别，$R^{-5/2}$ 权下任意有界紧支形状的磁窗趋于零，收敛于任意有限阶矩。这里无需另外假设磁标度极限为高斯。结论尚未排除方差重定以后有高斯标度极限。

证明对假设 $\limsup Rg_R>0$ 取反证。由[全部大半径上的比较](../plateau/drift.md#全部充分大的半径可用)有 $Rg_R\to a>0$，牛顿高斯磁极限及二荷替换成立。置
$$
     c_R=\frac{b_R}{\sqrt2\,g_R},\qquad u_j=c_{2^j}.
$$
此时 $c_R\to0$，$u_{j+1}/u_j\to1$。还知道对一切 $a'\le b'$ 且 $a'\to\infty$，
$$
                   u_{b'}/u_{a'}\le1+o(1)                           \tag{2}
$$
一致成立。步数有界时用相邻比，其余取步数趋无穷的子列，用[两尺度的一访比 (1)](../arrival/ratio.md#结论)。对任意一列不交的半开段 $[a_i,b_i)$，只要 $u_{b_i}\le u_{a_i}/2$，就有
$$
                    \sum_i\frac1{\log(2+b_i-a_i)}<\infty            \tag{3}
$$
由[同一切口的通量差](triangle.md#对二荷的推论)。

固定光滑非负非零径向函数 $f$，支在 $0<\alpha\le |x|\le\beta<\infty$ 的厚壳上。令
$$
      h_R(x)=\frac{f(x/R)}{\sum_y f(y/R)V(0,y)},\qquad
      V(0,y)=\langle z_0\bar z_y\rangle,\qquad
      a_k(j)=\frac{\langle z_0^k\bar z_{h_{2^j}}^k\rangle}{k!}.
$$
只取充分大半径，$0<a_k(j)\le1$，$h_R\lesssim R^{-2}$。由[一访的固定平滑替换](../plateau/drift.md#固定平滑的反射替换)有 $a_2(j)\sim u_j$。另一端，[四荷接触的绝对可和性](third.md#用张量三荷之和支付中心时间的方差)给
$$
                 \sum_{j\ge1}\frac{a_4(j)^2}{\sqrt j}<\infty .       \tag{4}
$$
确实在更宽的盒上取高度 $C R^{-5/2}$ 的非负窗，支配原点附近正比例盒内每个位置的 $h_R$ 平移乘 $R^{-1/2}$。由正展开，该处的 $A/R\gtrsim a_4(j)$，且 $H_R\lesssim\log(2R)$。有限个初始项可略。

## 一次跨越

给两个整数 $x<y$，记 $n=y-x,\ r=2^x,\ s=2^y$。取
$$
          D(n)=\left\lceil4\log_2(1+n\log 2)\right\rceil,
                             \qquad d=2^{x-D(n)} .
$$
存在固定 $m_0,j_0$、$0<\delta<1/4$ 及 $C$，只要
$$
     n\ge m_0,\qquad x-D(n)\ge j_0,\qquad
                             u_y/u_{x-D(n)}\ge1-\delta,             \tag{5}
$$
则同时对 $k=3,4$ 有
$$
   \boxed{\quad
      \log\frac{a_k(x)}{a_k(y)}
          \le C\log\!\left(2+\log(1/u_x)+\log(1/a_{k-1}(y))\right).
          \quad}                                                    \tag{6}
$$

先沿 $n\to\infty,\ x-D(n)\to\infty,\ u_y/u_{x-D(n)}\to1$ 的任一列推导统一界。取 $W=h_s$。由[指定真点的多组双标记 (2)](../replica/strip.md#结论)，在 $I=\{i:\alpha r\le |i|\le\beta r\}$ 内任一枚点的六个均匀分离的轨道位置满足[两槽比较 (3)](../positive/orbit.md#多组双标记与额外-k-根)，其中 $c=c_r$，常数可固定。所选 $d$ 与该页所需的对数幂半径只差固定倍率。$W$ 在立方对称下不变，故有[真实时间下界 (6)](../positive/orbit.md#晶格轨道)。$V(i,W)\lesssim1$ 于 $I$，由红外界及支撑间隙。于是[条件时间 (2)](duration.md#结论)给
$$
  \frac{\langle z_0^k\bar z_{h_r}\bar z_{W}^{k-1}\rangle}
                    {\langle z_0^k\bar z_W^k\rangle}
      \le C\Lambda
      \le C'\left(1+\log(1/u_x)+\log(1/a_{k-1}(y))\right)^{B'} .
$$
$A_k(W+t h_r)/A_k(W)$ 的 $k$ 个根参数非负，其算术均值即左边，乘积为 $a_k(x)/a_k(y)$。取几何均值就得 (6)。上述各上界常数沿任一这样的列可取相同的值，只须各列上充分晚。若 (5) 中不存在足够大的固定 $m_0,j_0$ 和足够小的固定 $\delta$，可取 $m_0,j_0\to\infty,\delta\downarrow0$ 的失败列，由 (2) 正好得到上述三项极限，矛盾。

## 只在相近的振幅之间跨越

取 $0<\eta<\delta/10$。从固定充分大的 $t_0$ 开始，令 $t_{i+1}$ 为 $t_i$ 以后首个 $u_j\le(1-\eta)u_{t_i}$ 的下标，记 $n_i=t_{i+1}-t_i$。因 $u_j\to0$ 总可取到，由相邻比有 $n_i\to\infty$，并可保证
$$
    (1-2\eta)u_{t_i}\le u_{t_{i+1}}\le(1-\eta)u_{t_i}.
$$
由首达定义，$t_i\le x\le t_{i+1}$ 时 $\log(1/u_x)\le C(1+i)$。还能推出
$$
                  \sum_i\frac1{\log(2+t_i)}<\infty .                \tag{7}
$$
确实取固定整数 $q$ 使 $(1-\eta)^q\le1/2$，将 $[t_{qi},t_{q(i+1)})$ 代入 (3)。因段长不超过右端点，得到右端点对应级数收敛，再按 $t_i$ 递增填充中间项。这里并未要求每一个较小降幅的短段都满足 (3)。

固定一个充分大的整数 $K\ge m_0$，以下只用 (6) 在同段内向前跨越。取
$$
                  B(h)=\left\lceil\exp((\log(K+h))^2)\right\rceil .
$$
当已经走到 $x=t_i+h$，允许的步数为
$$
                      K\le n\le 2B(h),
                             \qquad x+n\le t_{i+1}.                 \tag{8}
$$
确实有固定 $C_K$ 使 $D(n)\le h+C_K$，因为左边至多按 $C(1+\log^2(K+h))$ 增长。可把 $t_0$ 选得很大，使 $t_i-C_K\ge j_0$ 且 $u_{t_i-C_K}/u_{t_i}\to1$ 的误差在所需范围。由 (2) 及首达定义，
$$
         u_{x-D(n)}\le(1+o(1))u_{t_i},\qquad
         u_{x+n}\ge(1-2\eta)u_{t_i}.
$$
所以 (5) 成立。$D(n)$ 的回看范围不必先在每段开头空出 $O(\log n_i)$ 个下标。

从 $t_i$ 到段内任一距离至少 $K$ 的目标，用 (8) 至多需要
$$
                    C_K\big(1+\log\log\log(20+n_i)\big)
$$
次。若剩余距离不超过 $2B(h)$，直接结束。否则走 $B(h)$，剩余仍大于 $K$，而 $\log(K+h)$ 至少平方增长。所以 $\log\log(K+h)$ 至少翻倍，得到所述次数。选 $K\ge 16$，并取 $t_0$ 充分晚使所有 $n_i\ge K$。若目标在段首的前 $K$ 个指标内，$i\ge1$ 时从上一段的起点出发，以该目标代替上一段终点作同一分割。此时只需在上一段末端多允许 $K$ 步，相邻比趋一和 (2) 给出的 (5) 仍成立。$i=0$ 的这些值视为有限个初值。

## 先三荷再四荷

给 $J=t_i$，置
$$
                H_i=(i+1)\big(1+\log\log\log(20+J)\big).
$$
由刚才的分割，$t_0\le j\le J$ 的每一个目标都能从固定初值通过 $O(H_i)$ 次满足 (5) 的跨越到达。所有经过的下标 $v$ 满足 $\log(1/u_v)+\log(1/a_2(v))\le C(i+1)$。所以先对 $k=3$ 沿各自路径累加 (6)，得
$$
       \max_{t_0\le j\le J}\log(1/a_3(j))
                      \le C H_i\log(2+i).
$$
每次 (6) 读取的是较低一阶在**右端点**的值。现已能在原来任一条路径上使用 $k=4$，得到
$$
       \max_{t_0\le j\le J}\log(1/a_4(j))
                         \le C H_i\log(2+H_i).                     \tag{9}
$$

沿某个 $i\to\infty$ 的子列，
$$
                     H_i\log(2+H_i)=o(\log t_i).
$$
否则，令 $v_i=\log(20+t_i)$，将有
$$
           v_i\le C(i+1)(1+\log\log v_i)
                    \log\big(2+(i+1)(1+\log\log v_i)\big).
$$
这先给 $v_i\le i^2$ 于充分大的 $i$。确实若 $i<\sqrt{v_i}$，右侧至多 $C'\sqrt{v_i}(1+\log\log v_i)\log v_i=o(v_i)$。代回得 $v_i\lesssim i\log i\log\log i$，与 (7) 及 $\sum_{i\ge 3}1/(i\log i\log\log i)=\infty$ 矛盾。三重对数的分割次数在这里用到了。

故沿上述 $J=t_i$，由 (9) 对 $J/2\le j\le J$ 一致有 $a_4(j)\ge J^{-o(1)}$。仅这些下标对 (4) 的贡献已至少为 $J^{1/2-o(1)}$ 乘常数，矛盾。于是 (1) 成立。

最后按最大坐标的中面反射，$0\le V(0,x)\le g_{|x|_\infty}$。用 (1) 求盒内行和得到 $o(R^2)$，故 $R^{-5/2}$ 权的盒磁窗方差趋零。按绝对权的单轴实根矩上界或同号逐根比较，任意固定偶阶矩也趋零。这个归一化下场消失，尚须研究按自身方差归一后的非高斯性。
