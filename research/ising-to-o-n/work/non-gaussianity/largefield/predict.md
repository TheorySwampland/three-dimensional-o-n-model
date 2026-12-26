# 在全盒报告中按单弱腿的实际二点定标

**研究推导，待复核。** 沿用[全阶位置平方估计](all.md#结论)的三维零场最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点的偶周期热力学极限、W 及可积二荷纪录。$\mathcal Y$ 是主盒内所有颜色的拼接，$K$ 以下简写为含颜色的协方差，即空间磁核张量积单位阵。对盒内外任意非负磁窗的一根实轴 $U$，置 $k=\mathbb E\mathcal Y U$，$c=\|k\|_2>0$。不要求控制 $\|U\|_2/c$。该窗甚至可只含一枚距离任意大的真点。

## 结论

先用 $e^{b^{\mathsf T}\mathcal Y}$ 倾斜单层并归一，$b$ 为任意确定实向量场，$\|b\|\le C$。特别允许任意固定有界实剂量的非负主磁窗。再给出报告
$$
        H=A\mathcal Y+\xi,\qquad
             \xi\sim\mathcal N(0,I),\qquad
                    \|A\|_{\rm op}^2\le q_0<1 .
$$
噪声独立，$A$ 为任意确定实矩阵，报告维数不限。例如可用所有颜色及每个格点，逐点剂量为 $q_0/\lambda_R$，$\lambda_R$ 为未定标单轴磁核的算子范数。令
$$
         m_{\rm G}(H)=k^{\mathsf T}b+
              (Ak)^{\mathsf T}(I+A K A^{\mathsf T})^{-1}
                                      (H-A K b).
$$
则有某个 $p>2$，仅需依赖 $q_0$，使
$$
      \boxed{\qquad
         \left\|\mathbb E_b[U\mid H]-m_{\rm G}(H)
              \right\|_{L^p(\mathbb P_b)}
                               =o(c).
              \qquad}                                              \tag{1}
$$
这里一致于 $U,A,b$，右侧用的是原零场二点列。特别有
$$
    \operatorname{Var}_b(\mathbb E_b[U\mid H])
        =(Ak)^{\mathsf T}(I+A K A^{\mathsf T})^{-1}Ak+o(c^2).
                                                                    \tag{2}
$$
对固定 $p$，可选 $q_0>0$ 充分小取得 (1)。结论也可用在给定一部分线性报告以后再给其余部分的增益，只须拼成的 $A$ 仍在所示区间。此时先对给出全部和只给出第一部分的两个条件期望应用 (1)，再相减。误差单位仍为 $c$，没有按两次预测之差的大小再除一次。

## 报告密度和弱腿密度

用 $\gamma$ 表报告空间标准高斯。先不归一实场，记
$$
 \begin{aligned}
  L(H)&=\mathbb E\exp\{b^{\mathsf T}\mathcal Y+
                  H^{\mathsf T} A\mathcal Y-\|A\mathcal Y\|^2/2\},\\
  F(H)&=\mathbb E U\exp\{b^{\mathsf T}\mathcal Y+
                  H^{\mathsf T} A\mathcal Y-\|A\mathcal Y\|^2/2\}.
 \end{aligned}
$$
下标 $\rm G$ 表把 $(U,\mathcal Y)$ 换成协方差相同的联合中心高斯，于是 $F_{\rm G}=m_{\rm G} L_{\rm G}$。写 $D_n$ 为 Hermite 第 $n$ 阶正交投影。存在 $r>1$ 使
$$
     \sum_{n\ge0}r^{2n}\big(
        \|D_n(L-L_{\rm G})\|_{L^2(\gamma)}^2+
              c^{-2}\|D_n(F-F_{\rm G})\|_{L^2(\gamma)}^2\big)=o(1).
                                                                    \tag{3}
$$
把差改为任一项本身时上界改成 $O(1)$。特别 $\int L\,d\gamma=\mathbb E e^{b^{\mathsf T}\mathcal Y}$ 有界且至少一。

为证 (3)，用 [ $B_n,T_n$ 的记号](all.md#结论)。以 $F$ 为例，$D_n F$ 的二次均值范数是
$$
     \frac1{\sqrt{n!}}\left\|
        A^{\otimes n}\sum_{l\ge0}
               \frac{B_{n+l}[\cdot^{\otimes n},b^{\otimes l}]}{l!}
                             \right\|_{\rm F}.
$$
这是指数的 Hermite 展开。$L$ 用 $T_n$，高斯比较同理。可先在有限图使用，或逐阶对有界格点读数展开。比较高斯时报告协方差小于 $2I$，密度和一次磁矩确在 $L^2(\gamma)$。取 $r>1$ 满足 $r^2 q_0<1$。上述范数乘以 $r^n$ 后，按总次数 $j=n+l$ 分组，第 $j$ 组在所有 $n$ 上的平方和至多为
$$
          \frac{\|B_j\|_{\rm F}^2}{j!}
           \sum_{l=0}^j\binom jl (r^2q_0)^{j-l}
                                           \frac{\|b\|^{2l}}{l!}.
$$
对 $r^2 q_0<q<q'<1$，和式至多 $C_q q^j$，用
$\|b\|^{2l}/l!\le C_q(q-r^2 q_0)^l$ 即得。先对各组范数用三角不等式，再按 $(q/q')^{j/2}$ 用 Cauchy，[全阶比较 (1)](all.md#结论)在 $q'$ 上即证 (3)，其中任意逼近误差都对原弱腿单位 $c$ 计费。

## 正负幂

(3) 的各个整函数误差在某个 $p_1>2$ 的 $L^{p_1}(\gamma)$ 中也趋零，且 $\|L\|_{p_1}\lesssim1$。事实上第 $n$ 阶齐次高斯混沌的 $2m$ 次均值范数至多是其二次均值范数乘 $(2em)^{n/2}$。直接展开 Wick 乘积，共有至多 $(2mn)^{mn}$ 种跨词配对，每种收缩至多为系数张量二范数的 $2m$ 次幂，按每个指标只出现两次用迭代 Cauchy 即得。二阶矩中有因子 $n!$，给出该界。在 $2$ 与 $4$ 之间插值，把指数底数降到小于 $r$，再用 (3) 即得。若预给任意大 $p_1$，可先取 $2m\ge p_1$ 再取 $r$ 充分大，相应缩小 $q_0$。

另有一个不依赖维数的事实，
$$
                 \int L^{-a}\,d\gamma\lesssim_a1
                            \qquad(0<a<\infty).                     \tag{4}
$$
由 (3) 对单项的界，$\mathbb E_\gamma L^2+\mathbb E_\gamma\|\nabla L\|^2\le C$，导数部分在第 $n$ 阶二次矩多乘 $n$。因 $\mathbb E_\gamma L\ge1$，可取固定 $C'$ 使集合 $E=\{L\ge1/2,\ \|\nabla L\|\le C'\}$ 有一致正概率。$\log L$ 为实仿射指数积分的对数，故凸。用 $E$ 中每一点的切平面，
$$
                \log L(H)\ge-\log2-2C'\operatorname{dist}(H,E).
$$
该距离有一致的全部固定实指数矩。简证如下，对标准独立高斯 $G,G'$ 和任意一 Lipschitz 常数至多一的函数 $f$，有
$$
       \mathbb E e^{t(f(G)-\mathbb E f)}
           \le\mathbb E e^{t(f(G)-f(G'))}\le e^{\pi^2t^2/8}.
$$
沿 $G\sin u+G'\cos u$，$0\le u\le\pi/2$ 积一阶导数，用 Jensen，且每个位置的导向向量都是独立于当前位置的标准高斯，即得。可先光滑化。应用于距离函数，由其零集有固定正概率，负尾界也给均值有界。于是 (4) 成立。

## 实际后验

在 $\gamma$ 下，$m_{\rm G}/c$ 是一致有界均值及方差的仿射高斯。因此对每个 $2<p_2<p_1$ 有
$$
        \|F-m_{\rm G} L\|_{L^{p_2}(\gamma)}=o(c)
$$
由 (3) 的增强和 Hölder 即知。对 $2<p<p_2$，实际报告的密度为 $L/\int L\,d\gamma$，后验均值为 $F/L$。故所求误差的 $p$ 次矩至多
$$
           \int |F-m_{\rm G} L|^p L^{1-p}\,d\gamma=o(c^p)
$$
由 (4) 即得 (1)。对 $m_{\rm G}$ 的一、二次矩，按 (3) 可把报告律换成比较高斯报告律，分别付 $o(c)$、$o(c^2)$。于是 (2) 也成立。

## 允许预加块磁平方

还可在先验中加上 $\mathcal Y^{\mathsf T}J\mathcal Y/2$，只需
$$
            J\succeq0,\qquad
            \operatorname{tr}J\le C,\qquad
            J+A^{\mathsf T}A\preceq q_0 I,\qquad q_0<1 .
$$
这包含 $J=t vv^{\mathsf T}\otimes I_N$、$\|A\|^2+t\le q_0$。结论仍用 $c$ 定标。在 (1)、(2) 的右侧要将高斯比较改为同样加权以后的，亦即用
$$
        K_J=(I-KJ)^{-1}K,\qquad
        k_J=(I-KJ)^{-1}k
$$
替换 $K,k$。完成平方即得比较式，算子范数及 $\|k_J\|/c$ 有界。报告的高斯密度有二次矩，因
$I-K^{1/2}(J+A^{\mathsf T}A)K^{1/2}\succeq (1-q_0)I$，
所以 $\|A K_J A^{\mathsf T}\|\le q_0$。

只需验证 (3) 仍成立。先设 $J=B^{\mathsf T}B$、$B$ 有固定 $d$ 行。取 $r>1$ 使 $r^2q_0<1$，暂略线性场 $b$。总次数 $j=n+2m$ 的项使用
$$
            \big((rA)^{\otimes n}\otimes B^{\otimes 2m}\big) B_j,
$$
其中 $B_j$ 是外腿矩张量，并非矩阵 $B$。其二范数平方乘 $\binom jn$ 后至多为 $(r^2q_0)^j\|B_j\|_{\rm F}^2$，因为可将两种行矩阵上下拼接，按落在各组的槽数作正交分解，输入张量对称。后 $2m$ 槽再用 $d$ 维标准高斯的矩张量收缩并除以 $(2m)!$，这正好插入磁平方指数的第 $m$ 项。相对上述二范数界和 $1/\sqrt{j!}$，连同 Hermite 归一化只多付
$$
          \frac{\|\mathbb E G_d^{\otimes 2m}\|_{\rm F}}
                         {\sqrt{(2m)!}}
                       =\left(\frac{(d/2)_m}{m!}\right)^{1/2}.
$$
这里 $(x)_m$ 表上升阶乘，等式由两独立高斯的内积母函数 $(1-t^2)^{-d/2}$ 比较系数得到。该因子至多多项式增长，故仍可在 (3) 留下严格的几何余量。

一般情形，取 $J$ 最大 $d$ 个特征值作前一段，余下矩阵 $J_1$ 的二范数至多 $C/\sqrt d$。再有 $2l$ 枚槽给 $J_1$ 的第 $l$ 次幂，$h$ 枚槽给 $b$ 的第 $h$ 次幂，原来的两组共 $j$ 枚槽。相对新的总阶 $k=j+2l+h$ 的范数除以 $\sqrt{k!}$，额外系数至多为
$$
       \sqrt{\frac{k!}{j!(2l)!h!}}\,
       \frac{\sqrt{(2l)!}\,\|J_1\|_{\rm F}^l}{2^l l!}
                    \frac{\|b\|^h}{\sqrt{h!}} .
$$
取 $d$ 充分大及 $\epsilon>0$ 充分小，使 $r^2q_0+\|J_1\|_{\rm F}+\epsilon<1$。线性场末因子平方至多 $C_\epsilon\epsilon^h$。将上述系数连同 $(r^2q_0)^{j/2}$ 平方，按多项式定理求和，得严格几何衰减。总分组数及固定 $d$ 代价都只是多项式。故仍可用[全阶位置平方和](all.md#结论)，完成 (3) 及预加磁平方的推论。这一版本没有把预加场推到主磁根的极点。
