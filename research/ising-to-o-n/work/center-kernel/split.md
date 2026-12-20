# 横向符号的条件比例与精确能量

这是[两种条件端点概率](../embedding/association/terminal-rate.md)的双横向版本。那里在 XY 图上取一种有端场和一种无端场的符号，这里只用两种**都无端场**的符号。端点信号可以独立于背景场选择，交换两色按对称性完成。最后用于原球面柱中任意一对实际端场。

## 有限图

设 $N\ge3$，取有限连通单位球面铁磁图，边强 $J_{ij}\ge0$，连通性按正边计算。场在轴 $X$ 上，或更一般地垂直于两根给定的正交轴 $Y,Z$。取非负非零测试 $L,R$，令
$$
  D=L+R,\quad K_{ij}=\langle Y_iY_j\rangle,\quad
  u=KL,\quad v=KR,\quad z=u+v,\quad\gamma=L^{\mathsf T}K R .
$$
图和场暂时固定。$L,R$ 可以与实际纵场无关，本文的 $D$ 只表示它们的和。

给定各点在 $Y,Z$ 平面以外的坐标，及 $t_i=Y_i^2,\ s_i=Z_i^2$。记此条件为 $\mathcal A$。剩下的两组符号条件独立，各为零场铁磁 Ising，耦合分别是 $J_{ij}\sqrt{t_i t_j}$ 和 $J_{ij}\sqrt{s_i s_j}$。令
$$
 \begin{aligned}
        g_i&=\mathbb E[Y_i(D\cdot Y)\mid\mathcal A],&
        f_i&=\mathbb E[Y_i(L\cdot Y)\mid\mathcal A]/g_i,\\
        \bar g_i&=\mathbb E[Z_i(D\cdot Z)\mid\mathcal A],&
        \bar f_i&=\mathbb E[Z_i(L\cdot Z)\mid\mathcal A]/\bar g_i.
 \end{aligned}                                                         \tag{1}
$$
条件期望为普通图上的期望。所有分母几乎处处正，$0\le f_i,\bar f_i\le1$。特别 $g_i,f_i$ 仅依赖 $t$，带横线的量只依赖 $s$。其联合律在交换这两组量下不变。$\mathbb E g_i=\mathbb E\bar g_i=z_i$。

下文 $\sum_{ij}$ 计有向边，每条无向边两次；$\sum_{\{i,j\}}$ 则只计一次。

**定理。** 有精确恒等式
$$
 \boxed{\begin{aligned}
 &\sum_{ij} J_{ij}\mathbb E\big[\bar g_i g_j(f_i-f_j)^2\big]\\
 &\quad+\sum_i\mathbb E\big[(g_i+\bar g_i)
                          (L_i(1-f_i)^2+R_i f_i^2)\big]
           =2\gamma .
 \end{aligned}}                                                        \tag{2}
$$
更一般地，取 $[0,1]$ 上的 $C^2$ 凸函数 $\phi$，置
$$
       B_\phi(a,b)=\phi(a)-\phi(b)-\phi'(b)(a-b).
$$
则
$$
 \begin{aligned}
 &\sum_{ij} J_{ij}\mathbb E[\bar g_i g_j B_\phi(f_j,f_i)]\\
 &+\sum_i \mathbb E\!\left[
   L_i\{\bar g_i B_\phi(1,f_i)+g_i B_\phi(f_i,1)\}
  +R_i\{\bar g_i B_\phi(0,f_i)+g_i B_\phi(f_i,0)\}\right]\\
 &\hspace{28mm}=(\phi'(1)-\phi'(0))\gamma .
 \end{aligned}                                                          \tag{3}
$$
例如取 $\phi(x)=x^2$ 即为 (2)。这里的梯度 $f_j-f_i$ 在**同一整份振幅样本、同一个横向分量**上计算。不能直接把第二个比例改成 $\bar f_j$。

## 一　振幅微分与局部方程

在 $i$ 取旋转微分 $\mathcal D_iY_i=Z_i,\ \mathcal D_i Z_i=-Y_i$。对任意实向量 $a$ 写
$$
                 h_i=\mathbb E[Y_i(a\cdot Y)\mid\mathcal A].
$$
取光滑函数 $F=F(t,s)$，写 $\partial_i=\partial_{t_i}-\partial_{s_i}$。对 $(a\cdot Y)(D\cdot Z) F$ 分部积分，因 $\mathcal D_i F=2Y_iZ_i\partial_i F$，得
$$
 \mathbb E \sum_j J_{ij}(h_i\bar g_j-h_j\bar g_i)F
   =\mathbb E[(a_i\bar g_i-D_i h_i)F]+2\mathbb E[h_i\bar g_i\partial_iF].
                                                                         \tag{4}
$$
两色条件独立用于拆开四点项。纵场任意，只要在此旋转下不动即可。

取 $a=L$，$h_i=g_i f_i$。再在 $a=D$ 时把测试换为 $f_i F$。先令 $F$ 支在所有 $t_i,s_i>0$ 的内部，故换测试没有正则性问题。两式相减，得
$$
 \boxed{\qquad
         2g_i\partial_{t_i} f_i+
           \sum_j J_{ij}g_j(f_i-f_j)=L_i-D_i f_i .
 \qquad}                                                              \tag{5}
$$
这里用到 $\bar g_i>0$，以及 $f_i$ 只依赖 $t$。这是逐样本的式子，因为 $F$ 任意且条件期望在内部光滑。它等价于在位置 $i$ 以速度二减小 $t_i$、以速率 $J_{ij}g_j/g_i$ 移往 $j$、以速率 $D_i/g_i$ 停止的后向方程，停止值为 $L_i/D_i$。以下仅用局部方程，不需要对走到振幅边界后的过程作规定。

## 二　凸函数的等式

在 (4) 取 $a=L,\ F=\phi'(f_i)$，加上 $a=D,\ F=\phi(f_i)-f_i\phi'(f_i)$ 的式子。两导数项精确消去。正则性可先用共同光滑截断 $\chi_\epsilon(t_i)$，其在 $t_i\le\epsilon$ 为零，在 $t_i\ge2\epsilon$ 为一，导数至多 $C/\epsilon$。其余 $t_j$ 可先避开零再取极限，因为截断它们没有 $i$ 方向导数。截断导数的合并项含 $g_i\bar g_i\phi(f_i)\chi_\epsilon'(t_i)$，而 $g_i\le C t_i$，此处常数可依赖固定图。事实上 $Y_i$ 自项为 $D_i t_i$，其余项先给定全部别处符号，再用 $|\tanh(\sqrt{t_i}\sum_j J_{ij}Y_j)|\le\sqrt{t_i}\sum_j J_{ij}$。故截断导数的积分随 $\epsilon\downarrow0$ 趋零。若需要完全光滑的测试，可在振幅内部用光滑逼近。

对 $i$ 求和，交换部分 $i,j$，左边恰为
$$
              \sum_{ij}J_{ij}\mathbb E[\bar g_i g_j B_\phi(f_j,f_i)].
$$
右边为
$$
       \sum_i\mathbb E\Big[
          \bar g_i\{D_i\phi(f_i)+(L_i-D_i f_i)\phi'(f_i)\}
                            -D_i g_i\phi(f_i)\Big] .
$$
在 $\bar g_i$ 的系数中加减 $L_i\phi(1)+R_i\phi(0)$，并用 $\mathbb E\bar g_i=\mathbb E g_i$。再将 $g_i$ 一侧 $\phi(f_i)$ 按 $L_i,R_i$ 分别在一、零展开。用
$$
             \sum_i L_i\mathbb E g_i(1-f_i)
                  =\sum_i R_i\mathbb E g_i f_i=\gamma
$$
得到 (3)。这也说明为何不需要逐项估计振幅导数。

## 三　真实流中受控制的部分

以下假定 $N\ge4$ 且背景场仅沿 $X$，以使用[二阶支配](../ising-ii/prism/flow.md#二阶支配)。对 $d=D$，由 (1) 及该文 (2)，有
$$
          c_{ij}:=J_{ij}\mathbb E[g_i\bar g_j]
              =J_{ij}\mathbb E[\bar g_i g_j]\le J_{ij}z_i z_j .
$$
记真实有向流
$$
           I_{ij}=J_{ij}\langle(Y_iZ_j-Z_iY_j)(L\cdot Y)(R\cdot Z)\rangle .
$$
由条件独立及交换两色的对称性，
$$
 \begin{aligned}
 I_{ij}
   &=J_{ij}\mathbb E[g_i\bar g_j(f_i-\bar f_j)]
     =J_{ij}\mathbb E[g_i\bar g_j f_i-g_j\bar g_i f_j]\\
   &=P_{ij}+B_{ij},\\
 P_{ij}
   &=\tfrac12 J_{ij}\mathbb E[(g_i\bar g_j+\bar g_i g_j)(f_i-f_j)],\\
 B_{ij}
   &=\tfrac14 J_{ij}\mathbb E[(g_i\bar g_j-\bar g_i g_j)
                                  (f_i-\bar f_i+f_j-\bar f_j)] .
 \end{aligned}                                                         \tag{6}
$$
确实第一次写成条件期望时两项为 $g_i\bar g_j f_i(1-\bar f_j)$ 和 $g_j\bar g_i f_j(1-\bar f_i)$；交换第二项两色即得第一式。$P,B$ 都是反对称边函数。用 Cauchy 以及 (2)，得
$$
 \boxed{\qquad
     \sum_{\{i,j\}}\frac{P_{ij}^2}{J_{ij}z_i z_j}
           \le\sum_{\{i,j\}}\frac{P_{ij}^2}{c_{ij}}\le\gamma .
 \qquad}                                                              \tag{7}
$$
另对任一组无向边 $\mathcal E$，
$$
 \sum_{\{i,j\}\in\mathcal E}\frac{B_{ij}^2}{c_{ij}}
  \le \frac14\sum_{\{i,j\}\in\mathcal E}
       J_{ij}\mathbb E[(g_i\bar g_j+\bar g_i g_j)
                  \{(f_i-\bar f_i)^2+(f_j-\bar f_j)^2\}] .            \tag{8}
$$
这是用 $|g_i\bar g_j-\bar g_i g_j|\le g_i\bar g_j+\bar g_i g_j$。因 $\mathbb E(g_i\bar g_j-\bar g_i g_j)=0$，(6) 中 $B$ 是两色互换下同时反号的两个量的相关。

## 四　齐次中间场的后果

假设 $N\ge5$，$m_*=0$。取[齐次中间场的显著传输样本](../ising-ii/prism/uniform.md#两个确定性条件)。端间距离 $n$，横截面面积 $A\asymp n^2$，中间三分之一为 $B$，内场强 $w_n=b_n\log(2n)/n^2$，$b_n\to\infty$ 如该文选择，端场给出 $L,R$。若中心平移失败，沿异常尺寸列必有这种样本，且每个这种样本满足
$$
       \gamma\ge cA/(n\log(2n)),\qquad
               \sum_{i\in B} z_i \le C n^2\gamma/b_n,\qquad
                     0\le z_i\le1 .                                  \tag{9}
$$
取中间段中长度至少为 $\epsilon n$ 的任何连续子段，两端距离为 $l$，记从其左向右的全部纵边为 $\mathcal V$。则
$$
     \sum_{ij\in\mathcal V} I_{ij}=l\gamma,\qquad
     \sum_{ij\in\mathcal V} |P_{ij}|
          \le \sqrt{\gamma\sum_{\mathcal V} c_{ij}}
          \le C n\gamma/\sqrt{b_n} .
$$
此处只用守恒、(7)、(9) 和 $J_{ij}=\beta$。因此
$$
 \boxed{\quad
       \sum_{ij\in\mathcal V} B_{ij}=(1+o(1))l\gamma,\qquad
       \sum_{ij\in\mathcal V}\frac{B_{ij}^2}{c_{ij}}\ge c_\epsilon b_n\gamma .
 \quad}                                                              \tag{10}
$$
尤其 (8) 的右边在该段必须达到至少 $c_\epsilon b_n\gamma$。由 (2) 得到的**同一分量**的比例变化能量在全图至多 $2\gamma$，但异常要求**同一位置两个分量**的比例差在每个中间长段超过此量任意大的倍数。若能把 (8) 右侧在任一这样子段控制为 $O(\gamma)$，甚至只把 (6) 中相关的总有向贡献压到 $o(n\gamma)$，就能排除相应异常。这里尚未证明这一比较。
