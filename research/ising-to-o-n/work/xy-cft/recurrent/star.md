# 薄球壳排除三枚位置合并的星形项

**研究推导，待复核。** 在[跨组接触分解](boundary.md)的前件及记号下，证明
$$
                      \boxed{\qquad \alpha=0 .\qquad}               \tag{1}
$$
这里 $D(da,db)=da\,\sigma(d(b-a))$ 仍可非零。只用[有号四腿比较](../../continuity/cut.md#两个交叉配对)给出的
$$
                   \mathcal A(f,g;f,g)=S(f,f;g,g)\ge0
                 \quad(f\text{ 实},\ g\ge0).
$$
核心在于选 $f$ 使 $M(f,g)=fGg+gGf$ 的集中部分很小。$D$ 项对它是二次的，星形项仍留一阶。

## 一族近乎等势的概率窗

取[正规尺度 (2)](boundary.md#分解及尺度) $h\to0$。给 $0<\delta<1/4$，$q$ 为欧氏球壳 $h\le|x|\le (1+\delta)h$ 上的均匀概率，$H=Gq$。记 $A=H(h e_1)$。下列常数均对足够小的 $h$ 及所有这样的 $\delta$ 一致，
$$
 \begin{aligned}
          &A\asymp a_h,\qquad
                   \sup H\lesssim A,\qquad
          \sup_{\operatorname{supp}q}|H/A-1|\le e(\delta)
                                      \longrightarrow0,\\
          &\int q(u)q(u+v)\,du\lesssim (h^2|v|)^{-1}
                                     \mathbf1_{\{|v|\le 3h\}}
                      \qquad(v\ne0).
 \end{aligned}                                                       \tag{2}
$$
确实对于 $|x|=r$ 和均匀球面半径 $s$，距离的概率密度为
$t\mathbf1_{\{|r-s|\le t\le r+s\}}/(2rs)$。若 $r,s\in[h,(1+\delta)h]$，将两者换为 $h$，势的变化至多 $C(\delta+\delta^{2-p})a_h$。这是因为少于 $2\delta h$ 的积分可用 $G(t)\lesssim a_h(h/t)^p$，另一端及分母只有 $O(\delta)$ 误差。下界由 $G(3h)\gtrsim a_h$ 得到。$h/2\le r\le 3h$ 时同一积分给势的统一上界，余下位置直接用距离。将 $r,s$ 都按壳的径向分布抽取，再把距离密度除以 $4\pi t^2$ 即得卷积上界。

因此由[差向量测度的增长 (3)](boundary.md#最后一项的质量)，
$$
       \int q(a-z)q(b-z)\,dD(a,b)
             \lesssim h^{-2}\int_{B_{3h}} |v|^{-1}\,d\sigma(v)
             \lesssim A .                                           \tag{3}
$$
末步按二进壳，$t\le h$ 时 $\sigma(B_t)\lesssim t^3 A(h/t)^p$，和式收敛因 $p<2$。特别是 (3) 不付球壳薄度的负幂。

## 一阶为负而二阶很小的组合

取非零非负光滑紧支 $F$ 于 $K$。令 $z$ 在一座固定内盒，最后按该盒的均匀体积平均，记 $c_z=(GF)(z)\asymp1$。记 $q_z=q(\cdot-z)$、$H_z=G q_z$。取
$$
     b=\tfrac12+\epsilon,\quad 0<\epsilon<1/4,\qquad
             g=q_z,\qquad f=F-b(c_z/A)q_z .
$$
先取 $\delta$ 使 $e(\delta)\le\epsilon^2$，再沿正规列让 $h\to0$。$Gf$ 一致有界，在球壳上等于 $(1-b)c_z+O(\epsilon^2+h)$。由[星形项 (5)](boundary.md#一枚接触必在全对角)，
$$
 \begin{aligned}
      \mathcal A_\star(f,g;f,g)
       &=2\alpha\int [f(Gf)H_z^2+q_z H_z(Gf)^2]\\
       &=2\alpha A\,[c_z^2(1-b)(1-2b)+O(\epsilon^2+h+A^{-1})].
 \end{aligned}                                                       \tag{4}
$$
这里含 $F(Gf)H_z^2$ 的积分一致有界，因为 $G$ 局部平方可积，$q_z$ 是概率窗。另一方面
$$
             M(f,g)=q_z\,[GF-2b c_z H_z/A]+F H_z .
$$
方括号在球壳上为 $O(\epsilon+h)$，故 $D$ 项中两枚 $q_z$ 的费用至多 $C(\epsilon+h)^2 A$。余下各项在 $z$ 平均以后是 $o(A)$，下文给出细节。

## 剩余的测度项

记 $\nu_0$ 为从 $\nu$ 去掉[全对角 (4)](boundary.md#一枚接触必在全对角)的部分。若 $a\in K$，则其余两坐标均与 $a$ 不同，允许彼此相同。对紧区的任意 $u$，
$$
      \int H_z(u)^2\,dz\lesssim1,\qquad
                  \int q_z(u)\,dz\le1,
$$
第一式只在所取内盒上积分。对固定 $u\ne v$，
$$
                A^{-1}\int q_z(u)H_z(v)\,dz\longrightarrow0,
$$
且由 (2) 对所有 $u,v$ 有统一上界。因为 $q_z(u)$ 要求 $z$ 在距 $u$ 至多 $2h$ 的范围，$H_z(v)$ 受分离核的固定常数控制，而 $A\to\infty$。

所以 $D$ 中含一枚 $q_z$ 和一枚 $F H_z$ 的项按支配收敛是 $o(A)$，这里用到 $D$ 无对角质量。两枚 $F H_z$ 的项只付 $O(1)$。在 $\nu_0$ 项，$Gf$ 有界，故只须用 $|M(f,g)(a)|\lesssim q_z(a)+F(a)H_z(a)$ 乘 $H_z$ 在其余一枚位置的值。所需的不同点条件刚由 $\nu_0$ 保证。$\mu$ 项平均后也是 $O(1)$，直接对两枚 $H_z$ 用 Cauchy 即可。

将 (4) 和其余费用代入非负性，先除以 $A$ 再送 $h\to0$，得
$$
           0\le -c\alpha\epsilon+C(1+\alpha)\epsilon^2 .
$$
因常数与 $\epsilon$ 无关，故 (1) 成立。这个选择不要求 $G$ 是单一幂，也不需要由 $G^{-1}$ 直接构造平衡测度。
