# 公共高斯向量的径向方差与全矩阵实能量比较

**研究推导，待复核。** 在[非均匀秩一图](pencil.md)上还可以将相互作用以外的测试矩阵取为任意实对称矩阵，证明[树图实能量式 (5)](../arrival/tree.md#任意有限分量)。下述证明取 $N\ge4$。它只在无额外势的图上控制方差，与[对角势的全部剂量](pencil.md#结论)各有适用范围。

## 结论

有限零场铁磁单位球面图，$J_{ij}=a_i a_j$ 于 $i\ne j$，$a_i\ge0$。令 $X$ 为以 $s_i^{\mathsf T}$ 为行的自旋矩阵，$C_0$ 为实对称矩阵 $C$ 去掉迹的部分。对任意实对称矩阵 $H$，有
$$
    \boxed{\qquad
       \operatorname{Var}\operatorname{tr}(X^{\mathsf T}H X)
                \le\frac N{N-1}\mathbb E\|(X^{\mathsf T}H X)_0\|_F^2.
       \qquad}                                                       \tag{1}
$$
因此[真空行列式的对数二次型](../arrival/wedge.md#对数二次型)在原点对全体实对称方向非正。还可按[实能量的单点拼合](../arrival/tree.md#单点粘合)在一点拼合任意多份这样的图。以下可先令所有 $a_i>0$，最后由有限图的连续性撤去。

## 固定一根公共轴

在真实的 $N$ 个分量上用一枚标准正态向量作公共高斯场。令 $x>0$ 为其模方的一半，$e$ 为单位方向。配上球面相互作用的指数后，$x$ 的密度为
$$
    p(x)=\mathrm{const}\ e^{-x}x^{\kappa-1}\prod_i f_N(a_i^2 x),
           \qquad \kappa=N/2 ,
$$
$f_N$ 见[单点函数](pencil.md#单点的两个函数)。方向独立均匀。给定 $x,e$，各 $s_i$ 独立，密度正比于 $e^{u_i e\cdot s_i}$，其中 $u_i=a_i\sqrt{2x}$。本节各单点矩均在此条件律下计算，先省略下标 $i$。写
$$
  m=\mathbb E(e\cdot s),\quad w=\operatorname{Var}(e\cdot s),\quad
  v=\mathbb E(y\cdot s)^2\quad (y\perp e,\ |y|=1),\qquad
       k=1-Nv .
$$
对 $e,y$ 平面旋转分部直接给 $m=u v$，求场导数给 $dm/du=w$，单位长度给
$$
              w=1-(N-1)v-m^2=k+v-m^2 .
$$
$0<k<1$，因用 $\cosh(u e\cdot s)$ 加权后 $(e\cdot s)^2$ 的均值严格超过 $1/N$。设
$$
                b=\frac{v-w}v,\qquad
       c=-x^2\frac{d^2}{dx^2}\log f_N(a^2 x)
                           =\frac{u^2(v-w)}4\ge0 .
$$
这是对 $x$ 求导并用所引页的单点凹性。所以 $0\le b<1$。还有
$$
       m^2=k+vb,\qquad
       \frac{2k}{1+k}\le b\le
              \frac{2k}{1+k}\left(1+\frac{1-k}N\right).             \tag{2}
$$

为证后两个界，记点导数为 $u\,d/du$，由前式得到
$$
             \dot k=(1-k)b,\qquad
             \dot b=2Nk(1-b)/(1-k)-(N-2)b-b^2 .
$$
令 $l(k),r(k)$ 为 (2) 左右给出的两个函数。在 $b=l(k)$ 时，
$$
                  \dot b-l'(k)\dot k=8k^2/(1+k)^3>0 .
$$
在 $b=r(k)$ 时，
$$
     \dot b-r'(k)\dot k
      =-\frac{2k}{N^2(1+k)^3}\Big[
       N^2(1-k+3k^2+k^3)+2N(1-k)(1-3k)+2(1-k)^3\Big]<0 .
$$
括号正性用 $1-k+3k^2\ge11/12$ 及 $(1-k)(1-3k)\ge-1/3$。在 $u\downarrow0$ 时 $k,b\to0$，首项为 $k\sim u^2/[N(N+2)]$、$b\sim2k$，故上界从严格不等开始。对下界，固定 $k$ 后 $\dot b-l'(k)\dot k$ 作为 $b\ge0$ 的函数递减，故在 $b\le l(k)$ 时严格正。由零处极限及单调性，不可能在任何开段有 $b-l(k)<0$。这给 (2)。

## 按涉及的自旋数分开方差

记 $\|C\|_*^2=N\|C_0\|_F^2/(N-1)$，双线性型 $\langle\ ,\ \rangle_*$ 按此极化，$\operatorname{sym}D=(D+D^{\mathsf T})/2$。令
$$
       h_i=H_{ii},\qquad B_i=2\sum_{j\ne i}H_{ij}m_j,\qquad
       A=\sum_{i\ne j}H_{ij}m_i m_j=\tfrac12\sum_i B_i m_i,\qquad
       Z_i=s_i-m_i e .
$$
在给定 $x,e$ 后，将 $X^{\mathsf T}H X$ 分成条件均值、每个点的条件中心项和每对点的双中心项。各项彼此正交，用迹或任一固定线性泛函都成立。

* 迹的条件均值是 $A+\sum_i h_i$，而条件均值的 $\|\ \|_*^2$ 等于 $(A+\sum_i h_i k_i)^2$，因为 $\mathbb E[s_i s_i^{\mathsf T}\mid x,e]=v_i I+k_i e e^{\mathsf T}$。
* 每对 $i<j$ 贡献 $2H_{ij}\operatorname{sym}(Z_i Z_j^{\mathsf T})$。去掉标量系数，令 $\sigma_i=\mathbb E[|Z_i|^2\mid x,e]$，$b_{ij}=\mathbb E[(Z_i\cdot Z_j)^2\mid x,e]$。其平方半范数均值减去迹的方差是 $N(\sigma_i\sigma_j-b_{ij})/[2(N-1)]\ge0$，由条件独立和 Cauchy。
* 每个单点贡献 $B_i\operatorname{sym}(Z_i e^{\mathsf T})+h_i(s_i s_i^{\mathsf T}-\mathbb E[s_i s_i^{\mathsf T}\mid x,e])$。单项的平方半范数均值减去迹的方差为
$$
      B_i^2 N v_i/2+2B_i h_i m_i(1-k_i)+h_i^2(1-k_i^2).
$$
    确实第一项所用的平方半范数均值是 $w_i+N v_i/2$，迹方差是 $w_i$。单点未定心的 $s_i s_i^{\mathsf T}$ 平方半范数恒为一，迹也为一。与 $\operatorname{sym}(s_i e^{\mathsf T})$ 的内积是 $e\cdot s_i$，定心后给所示交叉项。

因此 (1) 只需
$$
  \operatorname{Var}_p A\le\mathbb E_p\left[
         (A+\sum_i h_i k_i)^2+\sum_i (1-k_i^2)\widetilde h_i^2+
                                 \sum_i d_i B_i^2\right],          \tag{3}
$$
其中
$$
 \begin{aligned}
    \widetilde h_i&=h_i+B_i m_i/(1+k_i),\\
    d_i&=N v_i/2-m_i^2(1-k_i)/(1+k_i)
      =\frac{(1-k_i)^2}{2(1+k_i)}(1-2b_i/N)>0.
 \end{aligned}
$$
这里 $b_i$ 仍是单点的 $(v_i-w_i)/v_i$，与双下标的 $b_{ij}$ 无关。

## 以径向曲率支付

写
$$
     e_i=\tfrac12\left(u_i w_i-m_i\frac{1-k_i}{1+k_i}\right)
         =\tfrac{m_i}2\left(\frac{2k_i}{1+k_i}-b_i\right).
$$
由 (2) 与 $d_i$ 的表达式，
$$
   \frac{e_i^2}{d_i}
        \le\frac{2m_i^2 k_i^2}{N(N-2)(1+k_i)},\qquad
   c_i=\frac{N m_i^2 b_i}{4(1-k_i)}
        \ge\frac{N k_i^2}{2(1-k_i^2)} .
$$
于是
$$
                  \frac{k_i^2}{1-k_i^2}+\frac{e_i^2}{d_i}\le c_i,
                                                                    \tag{4}
$$
这里用 $1+2/[N(N-2)]\le N/2$。因为 $x\,dm_i/dx=u_i w_i/2$，
$$
    x A'=(A+\sum_i h_i k_i)-\sum_i k_i\widetilde h_i+\sum_i e_i B_i .
$$
由加权 Cauchy，$(x A')^2$ 至多为 (3) 右端括号乘
$$
      1+\sum_i\left(\frac{k_i^2}{1-k_i^2}+\frac{e_i^2}{d_i}\right)
                     \le\kappa-1+\sum_i c_i=-x^2(\log p)'' .
$$
前一不等式要求 $\kappa\ge2$。现在用[一维方差不等式的证明](gram.md#对-gamma-变量积分)即得
$$
               \operatorname{Var}_p A
                     \le\mathbb E_p\frac{(A')^2}{-(\log p)''},
$$
从而有 (3)。分部积分仍合法，因为 $A$ 有界，$p$ 在零处与 $x^{\kappa-1}$ 同阶，在无穷远有指数尾且 $(\log p)'\to-1$。这完成 (1)。

上述常数的缺口在 $N=3$ 时集中于最后的曲率比较。此时 (4) 依然成立，因为 $m_i^2\le (1+2k_i)/3$ 给出 $m_i^2(1-k_i)\le3/8$，故比较中只需 $1+2(3/8)/3<3/2$。不过 $-\!x^2(\log p)''$ 中的常数项只余 $1/2$，上面的逐点估计没有补回这部分。

## 三分量的非负磁窗

对 $N=3$，仍可取得足以排除[磁极点等式](../arrival/polemode.md#正秩一增边后一个高斯向量的二次型)的固定余量。设 $f\ge0$，$M=\sum_i f_i s_i$，$G=\mathbb E|M|^2$，$l_i$ 任意实数，$H=ff^{\mathsf T}-\operatorname{diag}l$。则
$$
      \operatorname{Var}|M|^2
         \le\frac N{N-1}\mathbb E\|(X^{\mathsf T} H X)_0\|_F^2
                                +\frac13 G^2 .                     \tag{5}
$$
因而用[真二荷矩阵](../arrival/compound.md)记号，
$$
        \boxed{\qquad
        (l^{\mathsf T} A_{ff})^2
                    \le \tfrac43 G^2 l^{\mathsf T} K l .
          \qquad}                                                   \tag{6}
$$
这比磁极点所需的 $5/3$ 严格小。确实 $N\|(MM^{\mathsf T})_0\|_F^2/(N-1)=|M|^4$，故将 $l$ 改为任意实数倍后对 (5) 的二次式取判别式，就得到 (6)。

证明沿用 (3)，此处 $h_i=f_i^2-l_i$。因 $B_i\ge0$、$e_i\le0$ 及 $w_i>0$，
$$
            0\le x A'\le (A+\sum_i h_i k_i)-\sum_i k_i\widetilde h_i .
$$
记 $C=\sum_i c_i$。由 (4) 以前的 $c_i$ 下界，$\sum_i k_i^2/(1-k_i^2)\le C/\kappa$。故加权 Cauchy 及上节的一维方差界给出 (3) 右侧至少
$$
    \mathbb E_p\frac{(xA')^2}{1+C/\kappa}
        \ge(\kappa-1)\mathbb E_p\frac{(x A')^2}{\kappa-1+C}
        \ge(\kappa-1)\operatorname{Var}_p A .
$$
因此证明 (5) 只须 $\operatorname{Var}_p A\le G^2/\kappa$。

写 $p(x)=\mathrm{const}\ x^{\kappa-1}\exp(-V(x))$，$V$ 凸。分部积分给 $\mathbb E_p[xV']=\kappa$ 和 $\mathbb E_p[x^2V']=(\kappa+1)\mathbb E_p x$。在按 $x$ 加权的分布下，$x,V'$ 同为递增，故
$$
                  \mathbb E_p x^2\le(1+1/\kappa)(\mathbb E_p x)^2.
$$
每个 $m_i$ 递增，$m_i/\sqrt x$ 递减，因为它是 $v_i$ 的常数倍而 $u_i\,dv_i/du_i=w_i-v_i\le0$。故 $A$ 非负递增而 $A/x$ 递减。若 $A$ 不恒为零，则 $A/\mathbb E_p A-x/\mathbb E_p x$ 至多由正到负变号一次，且均值为零。乘上递增的 $A/\mathbb E_p A+x/\mathbb E_p x$ 后均值至多为零。因此
$$
             \operatorname{Var}_p A
                 \le(\mathbb E_p A)^2/\kappa\le G^2/\kappa .
$$
$A=0$ 时直接成立。由 $2-\kappa=1/2$ 即得 (5)。这里没有把 (6) 的常数改到一，也未在三分量证明任意实对称 $H$ 的 (1)。
