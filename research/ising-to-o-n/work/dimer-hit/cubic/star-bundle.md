# 平行二边路径的全强度有符号比较

## 结论

取任意整数 $N\ge3$，有限零场铁磁单位球面图上固定两点 $p,q$，取集合 $I$，其中每个点的全部邻点属于 $\{p,q\}$。两端之间可以有任意额外铁磁网络。记
$$
       t=s_p\cdot s_q,\quad g=\mathbb E t,\qquad
       V_\pm=\frac{s_p\pm s_q}{\sqrt2}.
$$
对支撑在 $I\cup\{p,q\}$ 的任意实列 $v$，置 $S=\sum_i v_i s_i$。则
$$
 \boxed{\quad
   \operatorname{Cov}(t,|S|^2)\le
          \frac{1-g}{N+g}(\mathbb E S\cdot V_+)^2
          -\frac{1+g}{N-g}(\mathbb E S\cdot V_-)^2 .
 \quad}                                                               \tag{1}
$$
特别地，$K_{2,m}$ 加两端直边时，指定两端点对的[增广矩阵](cycle-matrix.md#端点修正)在全部顶点上半正定。若每个中间点两臂均严格正，且 $I$ 非空，则 (1) 对每个非零列严格。此处没有对两臂之差的限制，亦允许各路径强度任意不同。

证明从[条件方差公式](balance.md#条件方差的一般准则)出发，用[角权根的质量移动](transport.md#分组比较)对每个中间点的全部根合并估计。最终的一元比较来自一个区间反演。

## 一条路径的量

先取 $I$ 非空，各点两臂强度都严格正。记
$$
       x=1+t,\qquad \tau=N-1,\qquad \gamma=\tau/2,\qquad
       d\nu(x)=\mathrm{const}\cdot [x(2-x)]^{\gamma-1}K(x)\,dx,
$$
其中 $K$ 是积分掉所有内点后得到的角权，$\nu$ 是实际的 $x$ 律。$K$ 正且不减。置
$$
      m=\mathbb E_\nu x,\qquad
       d\rho_+=x\,d\nu/m,\qquad d\rho_-=(2-x)d\nu/(2-m).
$$

现在只看一个中间点，其两臂强度记作 $a,b$。取
$$
       r=\frac{(a-b)^2}{2ab},\qquad Z=2ab(x+r),\qquad
       l(x)=\frac{L(\sqrt Z)}{\sqrt Z},\qquad
       R(x)=1-L(\sqrt Z)^2 ,
$$
$L(z)$ 是单点在强度 $z$ 的外场下沿外场的均值。条件均值在 $V_+,V_-$ 两方向的系数分别是 $(a+b)l/\sqrt2,\ (a-b)l/\sqrt2$，$R$ 是条件方差的迹。以下撇号作用在 $l,R$ 时指 $x$ 导数。定义
$$
   C(f)=-\operatorname{Cov}_\nu(x,f),\qquad
      c_\pm(f)=-\operatorname{Cov}_{\rho_\pm}(x,f),
$$
以及
$$
 \begin{aligned}
 u&=\frac{c_+(l)}{c_+((2-x)l)},&
 v&=\frac{c_-(l)}{c_-(-x l)},&
 P&=\frac{C(x(2-x)l')}{C(l)} .
 \end{aligned}                                                       \tag{2}
$$
这里单独写出的 $v$ 为一元比值，与测试列按语境区分。下面证明各分母严格正，并且
$$
          \boxed{\quad
  (r+2)u\,(\tau+P)+r v\,(\tau-P)\le\tau<
                                    \frac{C(R)}{C(l)} .
          \quad}                                                      \tag{3}
$$


## 单点与角度

由[单点极点公式 (5)](balance.md#单点的极点展开)，
$$
            l(x)=\frac1{ab}\sum_{k\ge1}\frac1{x+r_k},\qquad
                     r_k=r+\frac{j_{N/2-1,k}^2}{2ab}>r .
$$
所以 $d(x)=-l'(x)$ 严格正、递减，$(x+r)^2d(x)$ 不减。又
$$
                     \frac{l(x)}{d(x)}>2(x+r),                        \tag{4}
$$
因为 $L(z)$ 对 $z$ 的导数是严格正的方差，故
$L'(\sqrt Z)=l+2(x+r)l'>0$。这说明 $(2-x)l$ 与 $-x l$ 都严格递减，(2) 各比值的分母均严格正。

还有 $L''(z)<0$ 于 $z>0$。事实上
$L'=1-\tau L/z-L^2$，由单点级数 $L(z)=z/N-z^3/[N^2(N+2)]+O(z^5)$ 知 $L''$ 在原点右邻域负。若以后首次为零，该处
$$
          L'''=2\tau(zL'-L)/z^3-2(L')^2<0
$$
会矛盾。这里 $zL'-L<0$ 因为 $L(z)/z$ 递减。于是 $R=\tau l+L'(\sqrt Z)$，而第二项严格递减，这给出 (3) 右边的严格不等式。

对于 $W=x(2-x)$，
$$
                       -\tau<P\le0 .                                  \tag{5}
$$
下界来自 $\tau l+Wl'$ 的严格递减。确实对单个 $h_s=(2-x)/(x+s)$，
$\tau h_s+Wh_s'=(\tau-2)h_s+s h_s^2$ 严格递减，将 $l$ 的极点各自写成 $h_s$ 的正倍数加常数即可。上界只需
$\operatorname{Cov}_\nu(x,Wd)\le0$。给定 $|x-1|=t_0$ 时，$x$ 的条件均值为
$$
       1+t_0\,\frac{K(1+t_0)-K(1-t_0)}
                       {K(1+t_0)+K(1-t_0)} ,
$$
随 $t_0$ 不减，而 $W=1-t_0^2$ 递减。因此按 $W$ 重权使 $x$ 的均值不增。再按递减的 $d$ 重权仍然如此，证明 (5)。

## 两个差商的乘积

对区间上的概率 $\lambda$ 记
$$
      B_\lambda(t)=
       \int_{y<t<x}(x-y)\,d\lambda(x)\,d\lambda(y).
$$
则 $-\operatorname{Cov}_\lambda(x,f)=\int B_\lambda(t)(-f'(t))\,dt$。
以 $E_\pm$ 表示按 $B_{\rho_\pm}(x)d(x)\,dx$ 归一化后的期望。由 (4)，
$$
 \begin{aligned}
       u^{-1}&=E_+[l/d+2-x]>2r+2+E_+x,\\
       v^{-1}&=E_-[l/d-x]>2r+E_-x .
 \end{aligned}                                                       \tag{6}
$$

若把 $K$ 换成一，相应的 $\rho_\pm$ 记为 $\rho_\pm^0$，它们是缩放的 Beta 分布。直接微分并对照边界值得
$$
        B_{\rho_+^0}(x)\propto x [x(2-x)]^\gamma,\qquad
        B_{\rho_-^0}(x)\propto(2-x)[x(2-x)]^\gamma .
$$
由于 $K$ 不减，$B_{\rho_\pm}/B_{\rho_\pm^0}$ 不减。可用[角权的重权论证](parallel.md#不减的角权保持协方差符号)，该比是按 $y<t<x$ 上的密度 $(x-y)d\rho_\pm^0(x)d\rho_\pm^0(y)$ 取 $K(x)K(y)$ 的均值乘正常数。固定一坐标后另一坐标随此前坐标按似然比不减，因此先提高 $x$ 的下界，再提高 $y$ 的上界，每一步都使均值不减。

由 $(x+r)^2d(x)$ 不减，$E_\pm x$ 分别不小于下面两种概率下的均值 $\bar x_\pm$，
$$
    d\lambda_+\propto x[x(2-x)]^\gamma(x+r)^{-2}\,dx,\qquad
    d\lambda_-\propto (2-x)[x(2-x)]^\gamma(x+r)^{-2}\,dx .
$$
此处先取 $r>0$。下述反演给出
$$
                    (r+\bar x_+)(r+\bar x_-)\ge r(r+2).               \tag{7}
$$


具体地，对 $\lambda_-$ 乘以 $x+r$ 并归一化，再作变换
$$
    y=\frac{r(2-x)}{x+r},\qquad y+r=\frac{r(r+2)}{x+r},\qquad
              2-y=\frac{(r+2)x}{x+r}.
$$
这个变换自逆，Jacobian 的绝对值为 $r(r+2)/(x+r)^2$。代入可知所得律是 $\lambda_+$ 乘上 $(y+r)^{-2\gamma}$ 后归一化。因该因子递减，新律下 $y+r$ 的均值不大于 $\bar x_++r$。而由原律计算，这个均值是 $r(r+2)/(r+\bar x_-)$。这证明 (7)。

由 (6)–(7)，
$$
  (u^{-1}-r-2)(v^{-1}-r)>r(r+2),
            \qquad\text{即}\qquad (r+2)u+rv<1 .
$$
当 $r=0$，后一条直接由 (6) 得到。另有 $2rv<1$。若 $(r+2)u\ge rv$，则由 $P\le0$，(3) 左侧至多为
$\tau[(r+2)u+rv]$。若 $(r+2)u<rv$，由 $\tau+P>0$，该侧至多为 $2\tau rv$。于是 (3) 成立。

## 从一条路径到整图

对每个中间点恢复下标 $i$。给定两端后，各中间点独立。依[条件方差公式 (3)](balance.md#条件方差的一般准则)，将 (1) 右侧减左侧，再对两端的测试系数取下确界，得到
$$
      \sum_i v_i^2 C(R_i)
       -m D(\phi_+,\phi_+)+(2-m)\tilde D(\phi_-,\phi_-),
       \qquad
       \phi_\pm=\sum_i v_i\frac{a_i\pm b_i}{\sqrt2}l_i .              \tag{8}
$$
[质量移动公式 (5)](transport.md#分组比较)在每个中间点取 $f_i=l_i$。相应的角权对数导数为 $a_i b_i l_i$，故两通道中的 $F_i$ 分别为
$a_i b_i(2-x)l_i$ 和 $-a_i b_i x l_i$。额外两端网络的角权计入总和 $F$，但不放测试。两个通道的总导数公式分别给出
$$
 \begin{aligned}
     m D(l_i,\sum_j F_{j,+})&=C(\tau l_i+W l_i'),\\
   -(2-m)\tilde D(l_i,\sum_j F_{j,-})&=C(\tau l_i-W l_i').
 \end{aligned}
$$
因此 (8) 至少为
$$
  \sum_i v_i^2
    \left[
       C(R_i)-
       C(l_i)\big\{(r_i+2)u_i(\tau+P_i)+r_i v^{\rm ratio}_i(\tau-P_i)\big\}
    \right].
$$
这里 $v^{\rm ratio}_i$ 专指 (2) 的第二个比，$v_i$ 为原测试系数。用到
$(a_i\pm b_i)^2/(2a_i b_i)$ 分别为 $r_i+2,r_i$。每个方括号由 (3) 严格正。实际角权的极点逼近及取极限如[分组比较](transport.md#分组比较)所述，(2) 的分母已知严格正。

这证明只要某个中间点的测试系数非零，(1) 就严格。只测两端时，严格性来自[两个端点标量的符号](slope.md#差通道的拆分)。有零臂时取正强度趋于零的极限即可得到非严格版本，$I$ 为空时直接应用端点比较。
