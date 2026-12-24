# 两种符号与开放端点的积和式

研究推导，待复核。将[无迹二次扰动的行列式上界](quadratic.md)的 (1)、(2)、(5) 扩至**每个 $N\ge2$，允许任意非负同轴场**。不再要求保留三根空轴。关键在于每次只对一个二维平面中的一种无迹矩阵展开，于是闭合的奇长度乘积迹为零。对偶圈和任意长度的开链，两种零向量就够了。

## 固定实背景的两个相反增量

在任意有限各向同性铁磁图上写 $z=X+\mathrm iY$，用 $Z(p,q)$ 表示在固定垂直实背景外加 $p\cdot z+q\cdot\bar z$ 的配分。对任意非负实表 $p,q,a,b$，有
$$
   \boxed{\quad
    \log\frac{Z(p+a,q+b)}{Z(p,q)}
       \le (a\cdot\partial_p+b\cdot\partial_q)\log Z(p,q)
                + (a\cdot\partial_p)(b\cdot\partial_q)\log Z(p,q).
         \quad}                                                     \tag{1}
$$
特别令 $p=q=h/2$，$h$ 是任意非负场表，$m_i=\langle X_i\rangle$、$K_{ij}=\langle Y_iY_j\rangle$ 均在真实背景和此场下计算。则
$$
          \langle\exp(a\cdot z+b\cdot\bar z)\rangle
                \le \exp\{(a+b)\cdot m+2a^{\mathsf T}K b\}.         \tag{2}
$$
这是因为混合二阶核等于 $K+\operatorname{Cov}(X,X)$，逐项至多为 $2K$。

先看严格正的 $p,q$。固定 $p$，函数
$$
              R(t)=\partial_{p_i}\log Z(p,q+t b)
$$
在 $t\ge0$ 非降且凹。按[两荷源多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数)，暂时取相应的非负系数多项式。换 $q_j=1/y_j$ 并乘足够的单项式后，得到关于 $p,y$ 的实稳定多项式，这个单项式不影响 $R$。对上半平面的 $t$，令 $b_j>0$，此时每个 $y_j$ 都在下半平面。其余 $p$ 变量特化为正实数，固定的 $p_i$ 也取实数后，所得关于 $y$ 的多项式不恒零，故在这里不为零。若放开 $p_i$，作为它的多项式，所有根均在闭上半平面。对数导数为各个根的倒距离之和，故在实 $p_i$ 上 $\operatorname{Im}R(t)\ge0$。

因此 $R$ 是实有理 Pick 函数，极点全在负实轴，且
$$
               R(t)=A+Bt-\sum_j c_j/(t+\lambda_j),
                       \qquad B,c_j\ge0,\quad\lambda_j>0.
$$
这一式只须检查实极点附近的虚部符号以排除高阶极点及正留数，再对无穷远同样检查即可。由此得所述非降及凹性。回到实际配分时用局部一致逼近；有零坐标时由连续性得到所需结论。

现在先增 $q$，再增 $p$。每一次沿单一荷类前进时，配分对数不超过切线，由同号二阶的 Rayleigh 符号。第二次所用的一次导数在 $q+b$ 处，用刚证的凹性再以 $q$ 处的切线控制，逐项相加即得 (1)。

## 两腿一组

以下真实场只有 $hX$。有 $k$ 个标号组，每组两枚外腿都用非负表 $f_i$ 求和，单独编号。不许同组外腿互接。每枚外腿或接另一组的腿，或接真实场。将同组两腿在原处连起来后，每个分支成为圈或接场的链。这里只留所有圈都含**偶数个组**的匹配。把每条指定路按单位颜色计价，除以实际配分，所有这样的质量之和记为 $D$。写
$$
          A_{ij}=K(f_i,f_j)\ \ (i\ne j),\quad A_{ii}=0,
             \qquad u_i=\sum_x f_i(x)m_x .
$$
则
$$
  \boxed{\quad
    D\le C^k\,\Psi(A,u),\qquad
    \Psi(A,u)=\sum_\pi
         \prod_{i\in\operatorname{dom}\pi} A_{i,\pi(i)}
         \prod_{i\notin\operatorname{dom}\pi}u_i
         \prod_{j\notin\operatorname{im}\pi}u_j .
       \quad}                                                       \tag{3}
$$
$\pi$ 遍历 $\{1,\ldots,k\}$ 的两个等大子集间的双射，包括空双射。右边允许奇圈。

每组独立等概率选 $z$ 或 $\bar z$，两枚腿都取同一种。给每组正参数 $q_i$。用 (2)，其 $a$ 是所有选 $z$ 组的 $q_i f_i$ 之和，$b$ 是其余组的和。左端展开全部非负，因不同符号相接收缩为二，同号为零，接场为一。每个所需匹配都可沿圈和链交替选符号，所以被保留的概率至少 $2^{-k}$。取恰好每组两腿的项并对选择平均，得
$$
                D\le 4^k\,
             \frac{\exp(\sum_i q_i u_i+\sum_{ij}q_i q_j A_{ij})}
                  {\prod_i q_i^2}.                                 \tag{4}
$$

## 带空位的双随机缩放

先给 $u_i$ 加正小量，极小化 (4) 中的商。以 $\log q_i$ 为变量时，任意趋向无穷的序列都使目标趋于无穷，因而极小点存在。微分得到
$$
                  r_i+\sum_j q_i A_{ij} q_j=1,\qquad
                          r_i=q_i u_i/2.
$$
于是 (4) 指数内至多 $2k$。记 $\bar r=k^{-1}\sum r_i$，则
$$
       P=\begin{pmatrix}
        \operatorname{diag}(q) A\operatorname{diag}(q)&
                           r\mathbf1^{\mathsf T}/k\\
        \mathbf1 r^{\mathsf T}/k&
                   (1-\bar r)\mathbf1\mathbf1^{\mathsf T}/k
         \end{pmatrix}
$$
是 $2k$ 阶双随机矩阵。由[实稳定性给出的积和式下界](quadratic.md#给定组上的全部匹配)，$\operatorname{per}P\ge e^{-2k}$。另一方面按左上角所用的部分双射 $\pi$ 展开。若漏掉 $p$ 行及 $p$ 列，有
$(k!)^2/(k-p)!$ 种其余分配。提出 $\prod q_i^2$ 与 (3) 中该双射的权后，每种分配至多给 $2^{-2p} k^{-k-p}$，两者相乘至多一。故
$$
         e^{-2k}\le\operatorname{per}P
                        \le (\prod_i q_i^2)\Psi(A,u).
$$
代回 (4) 即得 (3)，再把 $u$ 的扰动送零。

## 分解测试矩阵

任意固定的一对内部坐标上取实无迹矩阵 $B$，先只考虑所有测试矩阵都是 $B$ 的实倍数，并取 $B$ 为以下三类中的一种。
$$
       \begin{pmatrix}1&0\\0&-1\end{pmatrix},
       \qquad
       \begin{pmatrix}0&1\\1&0\end{pmatrix},
       \qquad
       \begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
其它条目补零。无论分支上各个因子取 $B$ 或 $B^{\mathsf T}$，奇数个的乘积迹都为零。任意两端接场的链则可直接用范数一。因此[二次测试的圈与链展开](quadratic.md#有向链与圈)只需 (3) 中保留的匹配，得到该文 (1) 的结论，包括将幂级数系数先取绝对值的版本。这里 $B$ 所在的坐标平面与 (2) 为了计数所选的 $X,Y$ 平面无需相同。后者只用来限制单位质量之和。

通常实无迹测试矩阵逐个按上述固定基分解，所用基数和展开系数相对矩阵范数的上界都只依赖 $N$。以基为单位把 $Q$ 分成 $d$ 个实量，再用
$$
             \langle e^{t Q}\rangle
                    \le\prod_{j=1}^d
                          \langle e^{d t Q_j}\rangle^{1/d}.
$$
每种基需要的非负矩阵与向量都由[原文](quadratic.md#结论)的 $B,a$ 乘温度无关的常数逐项控制。故对 $N\ge2$ 均得该文 (1)、(2)、(5)。最后这一步只比较实指数矩，对一般矩阵不再声称逐项绝对值的精度。它也没有去掉[闭圈联合矩](quadratic.md#同时计数任意多条闭圈)中关于三根空轴的前提，因为那里的任意奇圈不一定消失。
