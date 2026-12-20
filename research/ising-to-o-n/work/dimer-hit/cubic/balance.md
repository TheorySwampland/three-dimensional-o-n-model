# 平行二边路径上的有符号增广比较

## 定理

固定 $N\ge3$。在零场有限铁磁单位球面图上取两个不同端点 $p,q$，有正强度路径相连。取任意多个中间点 $i$，每个中间点的邻点都在 $\{p,q\}$ 内，分别与两端有强度 $a_i,b_i$。两端之间可以另有任意铁磁图。设
$$
      |a_i-b_i|\le \frac{j_{N/2-1,1}}{\sqrt N}                       \tag{1}
$$
在每条两臂都严格正的路径上成立。$j_{\nu,1}$ 是第一类 Bessel 函数 $J_\nu$ 的第一个正零点。特别地，所有均衡的二边路径都允许，各路径之间的强度没有可比性要求。

令 $S=\sum v_i s_i$，总和取在上述中间点及两端，$v_i$ 任意实数。写
$$
       t=s_p\cdot s_q,\quad g=\mathbb E t,\qquad
       V_\pm=(s_p\pm s_q)/\sqrt2 .
$$
则
$$
 \boxed{\quad
   \operatorname{Cov}(t,|S|^2)\le
       \frac{1-g}{N+g}(\mathbb E S\cdot V_+)^2
      -\frac{1+g}{N-g}(\mathbb E S\cdot V_-)^2 .
 \quad}                                                              \tag{2}
$$
这是[端点增广矩阵](cycle-matrix.md#端点修正)的半正定条件，指定点对为 $p,q$。本页不在额外的两端图内部放测试点。

## 条件方差的一般准则

按[两端角权拆分](slope.md)置 $x=1+t,\ m=1+g,\ \tau=N-1$，$\nu$ 为实际的 $x$ 律。给定 $s_p,s_q$，记
$$
    \mathbb E[S\mid s_p,s_q]=\phi_+(x)V_++\phi_-(x)V_-,
       \qquad R(x)=\operatorname{tr}
                \operatorname{Cov}(S,S\mid s_p,s_q).
$$
沿用该文的 $Q,D,\tilde Q,\tilde D$，其中带波浪线的量由 $\tilde x=2-x,\ \tilde m=2-m$ 定义。用 $|V_\pm|^2=x,2-x$ 及 $V_+\cdot V_-=0$，(2) 的右侧减左侧等于
$$
      -\operatorname{Cov}_\nu(x,R)
           +m Q(\phi_+,\phi_+)-\tilde m\tilde Q(\phi_-,\phi_-).
$$
可在 $\phi_+,\phi_-$ 各加任意常数，即改动端点的测试系数。因
$Q(1,1)>0,\ \tilde Q(1,1)<0$，上式的最小值为
$$
  -\operatorname{Cov}_\nu(x,R)
               -mD(\phi_+,\phi_+)+\tilde m\tilde D(\phi_-,\phi_-).    \tag{3}
$$
因此只需处理条件均值模去常数的部分。

暂设端点角权的全部根因子为 $x+r$，$r>0$，重根分别计入。置
$$
 \begin{aligned}
    h_r&=\frac{2-x}{x+r},&
       \ell_r&=(\tau-2)h_r+r h_r^2,\\
    \tilde h_r&=-\frac{x}{x+r},&
       \tilde\ell_r&=(\tau-2)\tilde h_r-(2+r)\tilde h_r^2 .
 \end{aligned}
$$
若模去常数后
$\phi_+=\sum_r z_r h_r,\ \phi_-=\sum_r y_r\tilde h_r$，由[拆分公式 (2)、(5)、(6)](slope.md#任意多份的拆分)，
$$
 \begin{aligned}
  mD(\phi_+,\phi_+)
     &\le \sum_r m z_r^2 D(h_r,\sum_s h_s)
       =-\operatorname{Cov}_\nu(x,\sum_r z_r^2\ell_r),\\
  -\tilde m\tilde D(\phi_-,\phi_-)
     &\le-\sum_r \tilde m y_r^2 \tilde D(\tilde h_r,\sum_s\tilde h_s)
       =-\operatorname{Cov}_\nu(x,\sum_r y_r^2\tilde\ell_r).
 \end{aligned}
$$
故下列条件足以推出 (2)，
$$
                R(x)-\sum_r(z_r^2\ell_r+y_r^2\tilde\ell_r)
                        \quad\text{随 }x\text{ 不增}.                  \tag{4}
$$
在实际运用中只需要逼近式中部分因子的系数 $z_r,y_r$ 非零。下文说明如何取极限。


## 单点的极点展开

令
$$
       H(z)=\int e^{\sqrt z\,s_1}\,d\sigma(s)
           =\sum_{n\ge0}\frac{z^n}{4^n n!(N/2)_n},
              \qquad l(z)=2(\log H)'(z),
$$
$\sigma$ 为单位球面均匀概率，$(N/2)_n$ 为上升阶乘。则
$$
      l(z)=\sum_{k\ge1}\frac2{z+j_k^2},\qquad
       j_k=j_{N/2-1,k},\qquad \sum_k\frac2{j_k^2}=\frac1N .          \tag{5}
$$
这里只在 $z\ge0$ 使用。

为说明 (5)，由[球面单点的实根逼近](../../continuity/cone-source.md#单点逼近)，$H$ 是常数项为一、根严格负的多项式的紧收敛极限。每个逼近式在根 $-u$ 处对 $2(\log H)'$ 贡献 $2/(z+u)$。因 $H(0)=1$，可取共同的 $u\ge\epsilon>0$。给各个 $u$ 质量 $2/u$，总质量由原点导数收敛到 $1/N$。在 $[\epsilon,\infty]$ 上取弱收敛子列，有限处由零点计数的稳定性知，所得质量恰由 $H$ 的根给出，按重数计。$u/(z+u)$ 在无穷处延拓为一，故剩余无穷远的质量是 $\lim_{z\to\infty}l(z)=0$，这里用 $\sqrt z\,l(z)$ 是长度至多一的单点均值。由显示级数，$H(-w^2)$ 是
$\Gamma(N/2)(2/w)^{N/2-1}J_{N/2-1}(w)$。正零点均简单，由级数满足的二阶方程在正半轴上的初值唯一性即可得。这给出 (5)，并由积分得 $H(z)=\prod_k(1+z/j_k^2)$。若因子数有限则 $H$ 为多项式，与级数矛盾。

## 每条路径的余项

先看 $a=a_i,b=b_i$ 都正的一个中间点。给定端点方向，令
$$
       X=a s_p+b s_q,\qquad
       r_0=\frac{(a-b)^2}{2ab},\qquad
       Z=|X|^2=2ab(x+r_0).
$$
该点贡献角权 $H(Z)$，其因子参数为
$$
                      r=r_0+\frac{j_k^2}{2ab},\qquad k\ge1.
$$
条件均值为 $Xl(Z)$，条件方差的迹为
$R_i=Nl(Z)+2Z l'(Z)$，后一式是对外场的散度。由 (5)，
$$
    R_i=\frac1{ab}\sum_r\left[
                \frac{\tau-1}{x+r}+\frac{2(r-r_0)}{(x+r)^2}\right].
$$
在 (4) 中取
$$
      z_r=\frac{a+b}{\sqrt2\,ab(2+r)},\qquad
      y_r=\frac{a-b}{\sqrt2\,ab r}.
$$
确实由 $h_r=(2+r)/(x+r)-1,\ \tilde h_r=r/(x+r)-1$，模去常数后恰给出单点条件均值的两种系数。

在每个 $r$ 项上，$z_r^2\ell_r+y_r^2\tilde\ell_r$ 的二阶极点系数是
$$
     \frac{r(r_0+2)-(2+r)r_0}{ab}=\frac{2(r-r_0)}{ab},
$$
故与 $R_i$ 的相应系数抵消。剩下的一阶极点和常数项给出
$$
 R_i-\sum_r(z_r^2\ell_r+y_r^2\tilde\ell_r)
   =\mathrm{const}+\frac1{ab}\sum_r\frac{1}{x+r}
       \left[\tau+3-(\tau+2)
             \left(\frac{r_0}{r}+\frac{r_0+2}{r+2}\right)\right].
                                                                         \tag{6}
$$
可按有限个 $r$ 先作恒等变换，常数在 $x=0$ 处确定。注意
$(r_0+2)/(r+2)<1$，而 (1) 使得
$$
     \frac{r_0}{r}
       =\frac{(a-b)^2}{(a-b)^2+j_k^2}\le \frac1{N+1}
       =\frac1{\tau+2}.
$$
因此每个方括号严格正，(6) 是严格递减函数。

## 合并

中间点给定两端后独立。因此 $R=\sum v_i^2 R_i$，两个极点系数列分别由上面的 $z_r,y_r$ 在所属中间点乘以 $v_i$ 得到。只有一条正臂的点条件均值沿相应端点、系数为常数，条件方差的迹也恒定，故不影响 (4)。两臂全零同样处理。

对每个 $H$ 先只保留有限个根因子，对额外两端图用[实根角权逼近](shift.md#外端角权)，后者的所有根都取 $z_r=y_r=0$。用这些角权确定 $\nu$ 的逼近，用其余显示公式中对应的有限和作为 $R_i$ 与条件均值的逼近。由于 (5) 的总和有限，这些函数在 $[0,2]$ 上一致收敛。所有单极比较只需逼近的 $\nu$ 满足两个端点标量 $Q(1,1)>0,\tilde Q(1,1)<0$，由实际律的严格符号及收敛，对充分靠后的近似都成立。于是 (4) 对每个这样的近似成立，令极限回到 (3) 得证 (2)。

本页使用了 (1) 来保证 (6) 逐极递减。条件不满足时，单个方括号可以为负，这个证明没有给出一般不均衡路径的结论。
