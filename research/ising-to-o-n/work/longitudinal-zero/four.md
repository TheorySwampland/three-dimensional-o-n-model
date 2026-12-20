# 四点图的六条边都允许任意两端替换

设 $N\ge3$ 为整数。取四个底点 $1,2,3,4$，在六对点上各接任意零场铁磁单位球面两端图，内部点彼此不交且不碰底点。允许两端直边、并联和无耦合。$C_{ij}=s_i\cdot s_j$。则
$$
                   \boxed{\operatorname{Cov}(C_{12},C_{34})\ge0 .}  \tag{1}
$$
共端点情形由[共根图](hub.md)得到，因此任意两对底点内积都正关联。这里读数在底点上，不要求替换图内部的每一对键都正关联。$N=2$ 及 Ising 已有任意图上的 Ginibre 或 Griffiths 不等式，本证明只用 $N\ge3$。

更一般地，积分掉内部点后，任意四条交叉边 $13,14,23,24$ 可取[合格核](latitude.md)或它们的一致极限，$12,34$ 可取任意两端图的角权。与[四条指数交叉边](../dimer-hit/cubic/tetrahedron.md)和[一条测量边留空](opposite.md)相比，本页同时允许两条测量边上有作用和四条交叉边非指数。

## 固定纯幂的双角核

置
$$
             \alpha=(N-1)/2,\qquad
             x=(1+C_{12})/2,\quad y=(1+C_{34})/2 .
$$
先用独立球面先验。两对分别给定 $x,y$，其余方向仍独立按各对的均匀条件律。取交叉边指数
$$
  \begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
              r=a+b,\quad s=c+d,\quad p=a+c,\quad q=b+d,\quad n=r+s .
$$
全部是非负整数，行依次为 $1,2$，列为 $3,4$。记
$$
     F(x,y)=\mathbb E_0\left[
          \prod_{i=1,2;\ j=3,4}\left(\frac{1+C_{ij}}2\right)^{m_{ij}}
                                     \,\middle|\,x,y\right].
$$
下文证明它有展开
$$
  \boxed{\quad F(x,y)=\sum_{j=0}^{\min(r,s,p,q)}
                   c_j\,\lambda_j^{r,s}(x)\lambda_j^{p,q}(y),
                                            \qquad c_j\ge0 ,\quad}    \tag{2}
$$
其中
$$
  \lambda_j^{r,s}(t)=(1-t)^j
        \sum_{k=0}^{\min(r,s)-j}
          \binom{r-j}k\binom{s-j}k\frac{k!}{(\alpha)_k}t^k .
$$
记 $(\alpha)_k$ 为上升阶乘，空积为一。$F$ 的两个变量分别为**半移后的内积**，没有作角度平均以外的平滑。

由 (2) 很快推出 (1) 的纯幂情形。在 $0<t<1$，$\lambda_{j+1}^{r,s}/\lambda_j^{r,s}$ 随 $t$ 不增。确实除去前因子 $1-t$，剩余两多项式的同次系数比为 $(1-k/(r-j))(1-k/(s-j))$，随 $k$ 不增，故多项式之比不增。因而 (2) 中的两个核对 $j$ 有相同的比值次序。Cauchy–Binet 或把两个求和指标互换配对，得到 $F$ 对 $x,y$ 的所有保序二阶子式非负。乘上 $12,34$ 任意单变量非负权仍如此。相对独立 $\mathrm{Beta}(\alpha,\alpha)$ 的两个变量因此正关联。纯幂情形甚至允许在 (1) 中将两个点积各换为其有界递增函数。

## 一个使次数相等的微分方程

把每个单位自旋提升成空间 $\mathbb R^{1+N}$ 的向量 $(1,s_i)$，后两个点改用 $(1,-s_j)$。内积取
$$
          [(t,X),(u,Y)]=tu-X\cdot Y .
$$
每个提升向量都是此型的零向量，交叉边因子为这两个提升向量内积的一半。对每个空间坐标 $k$，同时在时间与该坐标作变换
$$
      (t,X_k)\longmapsto
          (t\cosh\theta+X_k\sinh\theta,\ X_k\cosh\theta+t\sinh\theta).
$$
它保持该型。对前两向量和后两向量分别记无穷小生成元为 $B_k,B'_k$。把未平均交叉乘积记为 $P$，按各向量齐次延拓后有 $(B_k+B'_k)P=0$。两算子作用于不同变量，故 $\sum_k B_k^2P=\sum_k (B'_k)^2P$。平方和各自在本对的共同空间旋转下不变，于是对两对分别旋转平均后仍有此等式。

写前对提升方向为 $(1,U),(1,V)$，$x=(1+U\cdot V)/2$。在双次数 $(r,s)$ 的齐次延拓上，
$$
    B_k=rU_k+sV_k+
     (e_k-U_k U)\cdot\nabla_U+(e_k-V_k V)\cdot\nabla_V .
$$
这是先取出两个时间分量的齐次次幂，再将空间分量除以各自时间分量得到的。记微分部分为 $D_k$，则 $D_k x=(1-x)(U_k+V_k)$。因此
$$
 \begin{aligned}
 \sum_k(D_k x)^2 &=4x(1-x)^2,\\
 \sum_k D_k^2 x &=(1-x)(2(N-1)-4x),\\
 \sum_k (rU_k+sV_k)D_k x&=2n x(1-x),\\
 \sum_k\big[D_k(rU_k+sV_k)+(rU_k+sV_k)^2\big]
     &=n(n+N-1)-4rs(1-x).
 \end{aligned}
$$
后对同理，两个空间向量同时取负不改变 $y$。消去共同常数并除以四，得到
$$
 \begin{aligned}
 L_{r,s}^{x}F&=L_{p,q}^{y}F,\\
 L_{r,s}^{t}
   &= t(1-t)^2\partial_t^2
       +(1-t)\,[\alpha+(n-1)t]\partial_t-rs(1-t).                    \tag{3}
 \end{aligned}
$$

$F$ 是关于 $x,y$ 的多项式，分别至多 $\min(r,s)$ 次与 $\min(p,q)$ 次。确实固定前对中次数较大的那个方向，较小次数的另一个方向分成平行比例 $2x-1$ 和正交方向乘 $2\sqrt{x(1-x)}$。后者只保留偶次，所得多项式次数不超过较小次数。后对同样处理。直接将 $f=(1-t)^j g$ 代入 (3)，并用 $g$ 的相邻系数比，得
$$
                   L_{r,s}\lambda_j^{r,s}
                          =-j(\alpha+n-j)\lambda_j^{r,s}.
$$
具体地 $g$ 满足
$$
 t(1-t)g''+[\alpha+(n-1-2j)t]g'-(r-j)(s-j)g=0 .
$$
在 $0\le j\le n/2$ 各本征值互异。前后两组多项式各自成为所需次数空间的一组基，(3) 使两边只能保留相同 $j$，这给出 (2) 的形式。还须证明 $c_j$ 的符号。

## 正的本征乘子

令 $\nu$ 为 $\mathrm{Beta}(\alpha,\alpha)$ 概率，$M=2\alpha+n$。对多项式 $f$ 作变换
$$
  (\mathcal T f)(t)
     =(1-t)^M\sum_{m\ge0} w_m t^m
                       \int x^m f(x)\,d\nu(x),\qquad
  w_m=\frac{(2\alpha+r)_m(2\alpha+s)_m}{m!(\alpha)_m}.                 \tag{4}
$$
该级数在 $|t|<1$ 解析。对每个 $j$ 有
$$
    \mathcal T\lambda_j^{r,s}=\gamma_j\lambda_j^{r,s},
       \qquad \gamma_j=\int\lambda_j^{r,s}\,d\nu>0 .                  \tag{5}
$$

为证 (5)，省去 $L_{r,s}$ 的次标，以 $\rho$ 记 $\nu$ 的密度。其相对 $\nu$ 的形式伴随为 $L^\dagger=(1-t)^{-M}L(1-t)^M$。这是因为二阶系数 $a(t)=t(1-t)^2$ 满足
$$
 \frac{(a(t)\rho(t)(1-t)^{-M})'}
        {\rho(t)(1-t)^{-M}}
                  =(1-t)[\alpha+(n-1)t],
$$
故 $L$ 相对密度 $\rho(t)(1-t)^{-M}$ 为散度形式加零阶项。在这个散度形式中对 $(1-t)^M t^m$ 与多项式分部积分，边界通量在零端为 $O(t^\alpha)$，在一端为 $O((1-t)^\alpha)$，故均为零。

展开
$$
 L^\dagger t^m
     =m(m+\alpha-1)t^{m-1}+b_m t^m
                       +(m+2\alpha+r)(m+2\alpha+s)t^{m+1}.
$$
中间系数无须取值。由于
$$
       w_{m+1}(m+1)(m+\alpha)
                  =w_m(m+2\alpha+r)(m+2\alpha+s),
$$
在 (4) 中先让 $L^\dagger$ 作用于 $x^m$ 或作用于 $t^m$ 后再求和，结果相同。于是 $\mathcal T L=L\mathcal T$。给定本征值与零点的函数值，(3) 在原点的解析解唯一，因为相邻幂的递推系数 $(m+1)(m+\alpha)$ 不为零。$\lambda_j^{r,s}(0)=1$，由此得到 (5)。

## 在一对反向时计算

现在取 $y=0$，即 $s_3=e,\ s_4=-e$。用 $R_1,R_2$ 表示与球面方向独立的两个 $\mathrm{Gamma}(2\alpha,1)$ 变量，率为一。记
$$
 \begin{aligned}
 A&=R_1(1+s_1\cdot e)/2,& B&=R_1(1-s_1\cdot e)/2,\\
 C&=R_2(1+s_2\cdot e)/2,& D&=R_2(1-s_2\cdot e)/2 .
 \end{aligned}
$$
在两自旋独立均匀时，这四个变量是独立的 $\mathrm{Gamma}(\alpha,1)$，由 Beta 密度及变量替换直接得到。余方向 $\eta,\xi$ 是独立的 $2\alpha$ 维均匀球面方向，且
$$
               R_1R_2 x= AC+BD+2\sqrt{ABCD}\,\eta\cdot\xi .
$$
设 $B_\alpha(v)=\sum_{m\ge0} v^m/[m!(\alpha)_m]$。则
$$
     \mathbb E_{\eta,\xi} B_\alpha(t R_1R_2 x)
                          =B_\alpha(tAC)B_\alpha(tBD).
$$
确实 $B_\alpha(t|w|^2)$ 是 $e^{2\sqrt t\,w\cdot s}$ 对独立 $2\alpha$ 维单位方向 $s$ 的球面平均，取 $w=\sqrt{AC}\,\eta+\sqrt{BD}\,\xi$，先对 $\eta,\xi$ 分别积分即可。

在 (4) 中，$\int x^mF(x,0)d\nu(x)$ 正是原来两自旋先验下 $x^m$ 乘四个交叉幂的期望。将两个径向矩 $(2\alpha)_{r+m},(2\alpha)_{s+m}$ 配回，得到
$$
 \begin{aligned}
 \mathcal T F(\cdot,0)(t)
  &=\frac{(1-t)^M}{(2\alpha)_r(2\alpha)_s}
        \mathbb E\big[A^a B^b C^c D^d B_\alpha(tAC)B_\alpha(tBD)\big]\\
  &=\frac{(\alpha)_a(\alpha)_b(\alpha)_c(\alpha)_d}
          {(2\alpha)_r(2\alpha)_s}
        \lambda_0^{a,c}(t)\lambda_0^{b,d}(t).                        \tag{6}
 \end{aligned}
$$
第二式对每对独立 Gamma 量用
$$
    (1-t)^{\alpha+a+c}\sum_{k\ge0}
      \frac{(\alpha+a)_k(\alpha+c)_k}{(\alpha)_k k!}t^k
        =\lambda_0^{a,c}(t).
$$
直接把左边代入上节 $g$ 的微分方程，取 $(r,s,j)=(a,c,0)$，用原点值一即得。非负项求和可先取 $0\le t<1$。

由 (2) 的形式及 (5)，(6) 左边是 $\sum_j c_j\gamma_j\lambda_j^{r,s}(t)$。由[圆盘乘积系数 (2)](disk.md)，右边在同一组基下的系数全非负。$\gamma_j>0$，故 $c_j\ge0$。这完成了 (2)。

## 从纯幂恢复六条边

$12$ 与 $34$ 上的作用已经可以任取正角权。先让其余四条边都为纯幂。对一条交叉边依次使用
$$
              K(C)=\sum_{m\ge0}
                \frac{2^m K^{(m)}(-1)}{m!}
                      \left(\frac{1+C}2\right)^m .
$$
各系数非负。以该边第 $m$ 项的整图配分给予混合权。给定 $m$，两测量边已有正关联。并且这两个测量读数的均值都随 $m$ 不减。确实从 $m$ 到 $m+1$ 只多乘 $(1+C)/2$，其均值变化与本测量边对交叉边 $C$ 的协方差同号。它们共端点，取该公共点为根，用[共根图](hub.md)即可，余下只需一个三角形的底图。此处两条测量边取任意合格核或实际两端图的角权。纯幂的负端零点先用 $(1+\epsilon+C)^m e^{\epsilon C}$ 乘正常数逼近，按乘法闭包合格。详见[次数混合](opposite.md#恢复四个任意图)。

于是按次数取全协方差时两个部分均非负。每次只恢复一条交叉边，四次以后得到 (1)。没有将各次幂混合后的整个双角密度直接断言为二阶全正。
