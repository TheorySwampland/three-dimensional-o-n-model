# 两条真实访问的归一概率差

**固定共形聚点上的条件结论，待复核。** 沿用[匹配后验](../relative/matched.md)及[根梯度](letter.md)。本页先在固定半径上取差商，再把半径送至无穷。只需在**同一基准律**上比较后验。允许两份实际访问在无穷表上互相奇异，未设有全粗表一致的解析更新。

## 有限盒对数密度差

令 $q$ 为基准固定律，$\mathscr R$ 为固定的粗化更新，$A,Y$ 为 $q$ 中相邻两级的字母。给出两列实际律 $q_i^\pm$，二者在每个固定盒上均趋于 $q$。沿正数 $d_i\to0$，考虑
$$
             \nu(f)=\lim_i (q_i^+ f-q_i^- f)/d_i                       \tag{1}
$$
对全部柱函数的极限。可以预先取共同子列。记 $\nu^+=\nu K$ 为经通道后的泛函，这里 $K$ 作用于粗测试，使 $K g(A)=E[g(Y)\mid A]$。它恰是两份 $\mathscr R q_i^\pm$ 在相同单位下的差商极限。$\nu^+$ 中的加号表示后一步。

设 $S_U$ 是 $\nu$ 在有限细表 $U$ 上关于 $q_U$ 的密度，$S_n=S_{B_n}$，$B_n$ 为半宽 $n$ 的格盒。取 $1<p<\infty,\ a<\infty$，要求
$$
                       \|S_n\|_{L^p(q)}\le C(1+n)^a .                \tag{2}
$$
这是对**极限**的条件。对 $p=2$，只需在每个固定 $n$ 有
$$
       \limsup_i d_i^{-1}\|\sqrt{q^+_{i,B_n}}-\sqrt{q^-_{i,B_n}}\|_2
                       \le C(1+n)^a .                              \tag{3}
$$
右侧范数用计数测度。有限盒各基准字母串概率严格正，逐点乘回两个平方根之和即得 (2)，常数乘二。也可直接从 (3) 抽取 (1)。与[平均后验的一阶余项](../armmotion/posterior.md)相比，这里只需要固定盒一阶极限，不估计两份实际律之间的二阶余量。

对 $U\subset V$，$S_U=E[S_V\mid A_U]$，且 $q S_U=0$。对任一位 $x\in U$，记
$$
   \nabla_{x,c}S_U(A)=S_U(A^{x=c})-S_U(A^{x=a_0})
$$
其中 $a_0$ 为参考字母。它正是 $q_i^\pm$ 在 $U$ 内给定其它位的该点条件比对数之差除 $d_i$ 后的极限。假设根有
$$
                     \nabla_{0,c}S_n\longrightarrow h_c
                                  \qquad\text{于 }L^1(q).           \tag{4}
$$
对输出也可要求相同的存在性，记为 $h^+$。传递定理只需输入的 (4) 及输出极限的可检测性。平移不变性使 (4) 对以各 $x$ 为心的盒成立，极限是 $h_c$ 的平移。

## 不同中心和真实细外部

先证明 (4) 在任意固定偏移的盒里仍有同一个极限。对 $U\subset V$、$x\in U$，置 $p_{V,c}=q(A_x=c\mid A_{V\setminus x})$。在 $A_{U\setminus x}$ 上有
$$
     S_U(A^{x=c})=
       E\left[S_V(A^{x=c})\frac{p_{V,c}}{p_{U,c}}
                   \,\middle|\, A_{U\setminus x}\right].            \tag{5}
$$
若 $U$ 含以 $x$ 为心的半宽 $n$ 盒，$V$ 在以 $x$ 为心的半宽 $C(1+n)$ 盒中，由[匹配分隔 (1)](../relative/matched.md#结果)，$\|p_{V,c}-p_{U,c}\|_{p'}\le C_p e^{-c_p n}$，$p'=p/(p-1)$。可以把 $U$ 中另给出的字母置于内、外端。由单点下界及 (2)，在 (5) 将比值换成一，$L^1$ 误差至多 $C(1+n)^a e^{-c_p n}$。选 $V$ 为以 $x$ 为心的较大盒，取根差后用 (4) 和鞅收敛，得所述结论。有限次指定改写只付固定倍测度代价，故 $h$ 满足单点改写的闭路恒等式。

对于以下传递，另要求有一个势的提升
$$
               h=\partial H,\qquad
               H=\sum_{r\ge0}H_r,\quad
       H_r\text{ 支在 }B_r,\qquad
            \sum_r (1+r)^3\|H_r\|_s<\infty\quad(s>1).               \tag{6}
$$
不要求 $s=p$。这里只需存在某个 $s>1$。对任意固定有界细位置集 $\Lambda$，令
$$
                   D_\Lambda
                       =\sum_{r,i:\ (i+B_r)\cap\Lambda\ne\varnothing}
                                             \tau_i H_r .
$$
它在 $L^s$ 中绝对收敛，且 $\nabla_x D_\Lambda=\nabla_x \sum_i\tau_i H=\tau_x h$ 对 $x\in\Lambda$ 成立，按两种字母之差理解。取 $M\to\infty$，有
$$
   \Big\|S_M-D_\Lambda-
          E[S_M-D_\Lambda\mid A_{\Lambda^c}]\Big\|_1\longrightarrow0. \tag{7}
$$
证明时把 $\Lambda$ 内逐位改成 $a_0$。沿路径的每一差都在 $L^1$ 中趋零，由 (4)、(5) 和有限改写的概率下界。固定 $\Lambda$ 后只有有限步。改写后的量只读外部，再以条件期望收缩得 (7)。这一步的常数可以随 $|\Lambda|$ 指数增长，因为先固定 $\Lambda$ 送 $M$，下一步在**已经得到的等式**里再送 $\Lambda$。无须在越来越大的盒上控制最坏外表。

## 粗细联合测试

在 $q(dA)K(dY\mid A)$ 上把 $\nu$ 延为 $\widehat\nu$。对柱测试 $f(A,Y)$，$\widehat\nu(f)=E[S_M f]$，只要 $M$ 覆盖 $f$ 读到的细位和产生相应粗字母所需的细格胞。对只读半宽 $n$ 内的细、粗位的测试，
$$
              |\widehat\nu(f)|\le C_b(1+n)^a\|f\|_{p'} .             \tag{8}
$$
因此用[按阶的层空间](../relative/graded.md#按阶的空间) $\mathcal S_{p'}$，允许在联合表上使用时，$\widehat\nu$ 有唯一连续延拓，且
$\widehat\nu(f)=\lim_M E[S_M f]$。确实，对半径 $r$ 层，若 $M$ 还没覆盖其所需细格胞，则 $M\le C_b(1+r)$ 也给 (8)，故可逐层换极限。只读粗字母时即为 $\nu^+$。

设 $\Lambda_n=b B_n+J_b$ 为 $B_n$ 涉及的全部细格胞，$B_n$ 可删去根的一枚输出，记删或不删后的集合为 $I_n$。记
$$
   \mathcal C_n=\sigma(Y_{I_n},A_{\Lambda_n^c}),\quad
   R_n f=E[f\mid\mathcal C_n],\quad
   R f=E[f\mid Y_I],\qquad I=\bigcup_n I_n .
$$
对固定有界局部 $f(A)$，有
$$
     R_n f,\ R f\in\mathcal S_{p'},\qquad
            |R_n f-R f|_{p',m}\longrightarrow0
                         \quad(m\text{ 任意固定}).                  \tag{9}
$$
这里是对联合表的层权。证明分两种半径。

* 先用完整的粗报告环，把保留或略去的根置于内端，所有额外远细位和粗位置于外端。由[匹配分隔](../relative/matched.md#结果)，$\|R_n f-R f\|_{p'}=O_f(e^{-c_{p'} n})$，对比基准是仅给 $Y_{I_n}$ 的条件期望。这也给 $R f$ 的局部指数逼近。
* 给定 $Y_{I_n}$ 后，只在半径 $\ell>C_b(n+1)$ 外放开更远的细表，用中间一条**完整的细字母环**作匹配分隔。$Y_{I_n}$ 由内端细表及私有数产生，故都可并入内端，环上已经给定的是未改动的细字母。于是用 $Y_{I_n}, A_{B_\ell\setminus\Lambda_n}$ 的预测逼近 $R_n f$，$L^{p'}$ 误差为 $O_f(e^{-c_{p'}\ell})$，适当增大 $C_b$ 即可。常数无需依赖粗字母串的最小概率。

两项先按总变差的一阶平均，再用有界性升到 $p'$。层权内，半径至 $C_b(n+1)$ 逐层用第一项粗界，后面用第二项，即得 (9)。

## 给定粗表的导数

令 $g$ 为固定有界局部的 $Y_I$ 测试。则
$$
 \boxed{\quad
  \widehat\nu(fg)-\nu^+(g\, R f)
          =\sum_{i\in\mathbb Z^3}
                   E\big[g\,\operatorname{Cov}(f,\tau_i H\mid Y_I)\big].
       \quad}                                                       \tag{10}
$$
按层及位置同时绝对收敛。特别对 $I$ 为全粗表，左侧的 $R f$ 就是 $\mathcal L f$。

证明如下。固定足够大 $n$，$g$ 在 $\mathcal C_n$ 中可测。由 (7)–(9)，
$$
   \widehat\nu((f-R_n f)g)
     =\lim_M E[(f-R_n f)g S_M]
     = E[(f-R_n f)g D_{\Lambda_n}].
$$
给定外部可测的那项乘 $g$ 后消失。若 $|i|_\infty>C_b(1+r)$ 且 $(i+B_r)\cap\Lambda_n\ne\varnothing$，可在根和 $i+B_r$ 之间放宽度 $c_b |i|_\infty$ 的完整粗报告环，$A_{\Lambda_n^c}$ 全部位于外端。由同一分隔，条件协方差的一阶平均至多 $C_f\exp(-c_{b,s}|i|_\infty)\|H_r\|_s$。可先对 $\tau_i H_r$ 截断，再用其边缘 $s$ 阶矩去尾。其余位置数至多 $C_b(1+r)^3$，用平凡界。由 (6) 可求和，对每个固定项以 (9) 和有界性换到任意有限矩，取 $n\to\infty$ 即得 (10)。

## 传回根对数比

现在略去粗根，$f=K_c(A)=\Pr(Y_0=c\mid A)$，$p_c(Y)=R K_c$。由私有数独立性，$\widehat\nu(K_c g)=\nu^+(\mathbf 1_{\{Y_0=c\}} g)$。由 (10)，
$$
       \nu^+\big[g(\mathbf 1_{\{Y_0=c\}}-p_c)\big]
               = E[g B_c],\qquad
        B_c=\sum_i\operatorname{Cov}(K_c,\tau_i H\mid Y_{\ne0}).     \tag{11}
$$
若输出在 (4) 的意义下有极限 $h^+$，左侧恰为
$$
                         E[g p_c(h_c^+-\sum_d p_d h_d^+)] .
$$
事实上先把 $p_c$ 截为给定 $Y_{B_n\setminus0}$ 的 $p_{n,c}$，由 (9) 同一尾界及 (8) 可取极限。在有限盒对输出密度 $S_n^+$ 先在根上求和，恰得 $p_{n,c}$ 乘其对数比导数的居中值。(4) 和概率的一致有界性给上述式子。故
$$
       h_c^+=B_c/p_c-B_{a_0}/p_{a_0}
             =\sum_i\big(E[\tau_i H\mid Y_{\ne0},Y_0=c]
                      -E[\tau_i H\mid Y_{\ne0},Y_0=a_0]\big).        \tag{12}
$$
最后一步逐项用 Bayes。等式在 $L^1$ 成立。若 $H\in\mathcal S$，由[根响应 (5)](letter.md#商上的作用)右侧正是 $\partial_c\mathcal P H$。因此真实双向割线只要满足 (2)、(4) 并有[缓增势提升](chart.md#一阶判据)，即已满足所需的正向真实更新。这里无需全 $a$ 边界比较或对所有 $y$ 的解析估计。

(2) 单独不保证 (4) 及 (6)。它首先给概率差的弱紧性和 (8)。还需在实际访问上控制归一根差的空间层、构造势提升，并排除归一向量在所有固定盒上均消失。以上三件事尚未由本页证明。
