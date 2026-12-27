# 任意真实转角的弦长余量

**有限多项式定理及原格应用，待复核。** 基础弦长界已由[任意多个端角](../../embedding/phase.md)给出。这里改变三元确定表示所用的全正基点，用[逐位置余量](loewner.md)控制相对弦长的严格差。转角可绕行任意圈，不要求每个梯度小。与[无界实净荷偏移](gradient.md)的区别是此处用 $e^{\mathrm i Q(\varphi)}$，没有沿用该文的局部性。

## 变动的正基点

取非零齐次实稳定多项式 $P$，系数非负，$P(\mathbf1)=1$，次数 $d$。记 $p=\log P$，$K_x=-p''(x)$ 为原变量下的二次型，$K=K_{\mathbf1}$，$L$ 为单项指数的协方差。对任意实角 $\theta$ 写 $z=e^{\mathrm i\theta}=a+\mathrm i b$。对任意正实基点 $x$，
$$
      \log|P(z)|\le F(x):=p(x)+
             \tfrac12\big[K_x(a,a)+K_x(b,b)-d\big].                \tag{1}
$$
确实在 $P(tx+ua+vb)/P(x)$ 上应用[三元双曲确定表示](../../embedding/phase.md#齐次稳定多项式)，写成 $\det(tI+uA+vB)$，$A,B$ 实对称。因为 $x>0$，沿 $x$ 双曲的论证与全一点相同。取 $M=A+\mathrm i B$，用 $\log\det(M^*M)\le\operatorname{tr}(M^*M)-d$ 即得。$M$ 奇异时左侧取负无穷。

由齐次性及 $a^2+b^2=\mathbf1$，
$$
   F(\mathbf1)=-\tfrac12 z^*Lz,\qquad
   F'(\mathbf1)[g]=a_g(a)+a_g(b),\qquad
   a_g(f)=K(g,f^2)-\tfrac12p'''(\mathbf1)[g,f,f].                   \tag{2}
$$
对 $\|g\|_\infty\le1/2$，有
$$
 \boxed{\quad
     -\log|P(z)|-\tfrac12 z^*Lz
              \ge a_g(a)+a_g(b)-C K(g,g).
     \quad}                                                       \tag{3}
$$
这是沿 $x=\mathbf1-s g$，$0\le s\le1$ 的 Taylor 上盖。确实对 $f=a,b$ 分别在 $x,g,f$ 上重新用三元表示，所得 $G,U$ 满足
$$
       K_x(g,g)=\operatorname{tr}G^2,\qquad \|U\|\le2,\qquad
       |p^{(4)}(x)[g,g,f,f]|\le 6\|U\|^2\operatorname{tr}G^2 .
$$
第二式因 $x+t f>0$ 于 $|t|<1/2$，第三式由对数行列式展开，两枚 $G$ 用 Hilbert–Schmidt 范数。又 $K_x(g,g)\le4 K(g,g)$，因为 $P(\mathbf1-sg)=\prod_j(1-s\lambda_j(g))$，各 $|\lambda_j(g)|\le1/2$，参见[双曲根 (2)](fourth.md#双曲根的比较)。故 $|F''(x)[g,g]|\le C K(g,g)$，证 (3)。这里各个三元表示可以分别选取，不要求在四个方向上共用同一组矩阵。

## 正场点表

用[局部下界](deficit.md)的三维临界自由 XY，$h/H_R$ 在正紧段。$Q$ 为净计数，$\theta$ 为有界紧支实角，$z=e^{\mathrm i\theta}$，定义
$$
  D(\theta)=-\log E e^{\mathrm i Q(\theta)},\qquad
  T(z)=\tfrac12\iint\mathcal K(x,y)|z(x)-z(y)|^2\,dx\,dy,\qquad
  E_B(z)=\iint_{B^*\times B^*}|z(x)-z(y)|^2\,dx\,dy .
$$
$\mathcal K$ 是齐次横向核乘两枚场端剂量，按物理位置作密度。则有
$$
  \boxed{\quad
     \tfrac12 T(z)+c\sum_B E_B(z)^2
                  \le D(\theta)\le\tfrac12 T(\theta).
       \quad}                                                      \tag{4}
$$
上界对每个紧支实提升都成立，沿用[实边相位的二次上界](../../walsh/finite/opposite.md#任意相位)。有限图的特征函数是两个真实自旋配分之比，故为正，在极限由上界保持正性。下界在[负号取补](../operator/cover.md)中取两号相同的角，固定单项式不影响绝对值。

令 $A_B(f)$ 为[指定位置的全部正号余量](deficit.md#指定格点的响应)。在 (3) 取只读正号、各单位胞内为 $g_B$ 的权。$K(g,g)\le C\sum_B g_B^2$，而
$$
      a_g(a)+a_g(b)=\sum_B g_B A_B,\qquad
                    A_B=A_B(a-1)+A_B(b).
$$
常数不改变余量。各 $A_B$ 一致有界，因为[互补分解 (5)](loewner.md#全部变量取补)逐位置上盖为实际二次差的行积分，$\int\mathcal K(x,y)\,dy$ 有界。取 $g_B=\delta A_B$，先限有限个胞，再送全集，$\delta>0$ 足够小固定。便得 $\tfrac12 T(z)$ 以外的余量至少 $c\sum_B A_B^2$。最后由[十步卷积比较 (7)](deficit.md#十步的两端)，
$$
              E_B(z)\le C\sum_{B'\ \text{距 }B\text{ 至多 }C}A_{B'}.
$$
这里 $A_B$ 亦可只用无限格的逐位置响应公式作下界。证得 (4)。由带权局部收敛，(4) 对每个连续聚点成立。

## 线性波长的角度

取连续聚点和固定 $t>0$，$g\in C_c^\infty(\mathbb R^3)$ 为任意实函数。记
$$
       d_L=L^{-3}D(L g(\cdot/L)),\qquad
       P_0(v)=\tfrac12\int (1-\cos(v\cdot y))\,d\mathcal K(y)
$$
其中 $\mathcal K$ 改写为位移测度，$\rho=\tfrac12\int y_1^2\,d\mathcal K(y)$。有
$$
 \boxed{\quad
      \int\!\left[P_0(\nabla g)+c\min(1,|\nabla g|^4)\right]
       \le\liminf_L d_L\le\limsup_L d_L
                         \le\tfrac{\rho}{2}\int|\nabla g|^2 .
       \quad}                                                       \tag{5}
$$
前两项的积分均在物理空间。对 $T(z)$ 与 $T(\theta)$ 直接用位移矩和差商。对胞余量取
$B_0^*=[-1,2)^3$，
$$
     J(v)=\iint_{B_0^*\times B_0^*}
                |e^{\mathrm i v\cdot r}-e^{\mathrm i v\cdot s}|^2\,dr\,ds
                      \asymp\min(1,|v|^2).
$$
这是因零处的二阶矩正定，非零处为正，无穷远的胞 Fourier 系数趋零。将 $L g$ 在每胞中心作一次 Taylor，Riemann 和给 $\int J(\nabla g)^2$，证 (5)。这为真实角度的长波代价增加相对于弦长的严格项。尚未由此证明 (5) 中的极限存在，也没有在真实角度下使用实净荷偏移的解析延拓。
