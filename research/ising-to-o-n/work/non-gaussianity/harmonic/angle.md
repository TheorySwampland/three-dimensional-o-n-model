# 三分量中两角度的加权矩

**研究推导，待复核。** 这是给[树宽二的删点比较](series.md)用的积分不等式。把三枚自由单位自旋中的一枚在另外两枚张成平面的垂直投影平方放进权里。两个角度都可带任意多份仿射因子。只对因子中的常数项证明联合对数凹。

## 两角度积分

取独立均匀的 $p,q,y\in S^2$，令
$$
     t=\frac{1+p\cdot q}2,\qquad X=\frac{1+p\cdot y}2,\qquad
      Y=\frac{1+q\cdot y}2,\qquad
     Q=|\operatorname{proj}_{\{p,q\}^\perp}y|^2 .
$$
设 $K(t)$ 在 $[0,1]$ 上严格正、光滑、对数凹，有在此区间收敛的非负幂级数。特别地，可以取外部任意两端铁磁图在内积 $2t-1$ 的[有效角权](../../longitudinal-zero/terminal.md#定理)，由该文 (1)、(3) 即可。则在 $a_i,b_j>0$ 上，
$$
   \boxed{\quad
     \log\mathbb E\left[ Q K(t)
                  \prod_i(X+a_i)\prod_j(Y+b_j)\right]
                         \quad\text{关于全部 } a_i,b_j\text{ 联合凹}.
        \quad}                                                      \tag{1}
$$

### 混合矩

将参考律按 $Q K(t)$ 倾斜，归一化后写
$$
          M_{mn}=\mathbb E_* X^mY^n,\qquad
          g_l=\frac{\int_0^1 t^l K(t)\,dt}{\int_0^1 K(t)\,dt}.
$$
给定 $p,q$，原来 $y$ 在它们所张平面上的投影 $z$ 相对面积的密度正比于 $(1-|z|^2)^{-1/2}$。乘 $Q=1-|z|^2$ 后正是均匀 $S^4$ 的二维投影密度。条件归一常数不依赖 $p,q$，所以 $t$ 按 $K$ 倾斜均匀律。

等价地，给定 $t$，取独立标准四维实高斯 $U,V$，置 $R=(|U|^2+|V|^2)/2$，则
$$
                X=\frac{|U|^2}{2R},\qquad
             Y=\frac{|\sqrt t\,U+\sqrt{1-t}\,V|^2}{2R}.
$$
两种表示中 $X$ 均为 $\operatorname{Beta}(2,2)$，给定 $X$ 后的 $Y$ 均为
$tX+(1-t)(1-X)+2\sqrt{t(1-t)X(1-X)}\,Z$，其中 $Z$ 是均匀 $S^3$ 的第一坐标。且 $R$ 独立于这两个比值，服从形状四、率一的 Gamma 律。高斯积分给
$$
     \mathbb E[e^{uRX+vRY}\mid t]
                  =\big((1-u)(1-v)-tuv\big)^{-2},
$$
所以
$$
  M_{mn}=\frac{(2)_m(2)_n}{(4)_{m+n}}
       \sum_{j=0}^{\min(m,n)}
                      \binom mj\binom nj\frac{g_j}{j+1}.            \tag{2}
$$
括号下标是升阶乘。

### 一个整数的方差

写 $A=m+1,B=n+1,S=A+B$。给 $L\in\{1,\ldots,\min(A,B)\}$ 分配概率
$$
         \pi_l\propto\binom Al\binom Bl l g_{l-1},
$$
即 (2) 和式按 $L=j+1$ 的归一权。记 $\theta=\mathbb E_\pi L$、$V=\operatorname{Var}_\pi L$。当 $S>2$，
$$
    \boxed{\qquad
      \theta\ge AB/S,\qquad
      \frac{(A-\theta)(B-\theta)}S\le V
                 \le\frac{(A-\theta)(B-\theta)}{S-2}.
          \qquad}                                                  \tag{3}
$$
取
$$
     d_0=0,\qquad
     d_l=l(l+1)(g_{l-1}/g_l-1)\quad(l\ge1).
$$
则
$$
         0\le d_l\le l+1,\qquad 0\le d_l-d_{l-1}\le2.               \tag{4}
$$
确实，以 $\mathbb E_l$ 表按 $t^l K(t)$ 归一。对 $t^l(1-t)K(t)$ 分部，得到
$$
     \frac{d_l}{l+1}
         =1-\mathbb E_l[(1-t)(\log K)'(t)].
$$
括号中非负不增，故该比不超过一，且随 $l$ 不减。非负性由 $g_{l-1}\ge g_l$。这给出第一项和增量下界。

为控制增量上界，写 $K(t)=\sum_{a\ge0}c_a t^a$。于是
$$
               d_l=\mathbb E_{\sigma_l}\frac{l(l+1)}{l+a},
                \qquad \sigma_l(a)\propto \frac{c_a}{l+a+1}.
$$
从 $\sigma_l$ 到 $\sigma_{l+1}$ 的密度比随 $a$ 不减，右侧函数则随 $a$ 不增。且对 $l\ge1$ 固定 $a$ 时，此函数从 $l$ 到 $l+1$ 的增长至多为
$(l+1)/(l+1+a)\cdot2\le2$。另有 $d_1\le2$，即得 (4)。

令 $D_l=(A-l)(B-l)$。由相邻概率比，
$$
 \mathbb E_\pi D_L h(L+1)
       =\mathbb E_\pi\left[(L(L-1)+d_{L-1})h(L)\right] .
$$
取 $h=1$ 得 $(S-1)\theta=AB-\mathbb E_\pi d_{L-1}$，由 (4) 得 $\theta\ge AB/S$。再取 $h(l)=l-\theta$ 得
$$
      (S-1)V+\operatorname{Cov}_\pi(L,d_{L-1})
          =\mathbb E_\pi D_L=(A-\theta)(B-\theta)+V .
$$
按两份独立样本作差，由 (4) 协方差在 $[0,2V]$ 内，得到 (3)。

## 从矩表到多变量对数凹

我们证明
$$
 \begin{aligned}
         M_{mn} M_{m-1,n-1}&\ge M_{m-1,n}M_{m,n-1}\quad(m,n\ge1),\\
        R_{mn}&=\frac{m M_{m-1,n}+n M_{m,n-1}}{M_{mn}}
                            \quad\text{逐坐标不减}.
 \end{aligned}                                                       \tag{5}
$$
零倍的项不读取下标 $-1$。由 (2) 有
$$
     \frac{m M_{m-1,n}}{M_{mn}}=(S+1)\frac{A-\theta}{A},\qquad
     \frac{mn M_{m-1,n-1}}{M_{mn}}
                              =S(S+1)\frac{\mathbb E_\pi D_L}{AB}.
$$
故第一条恰是 (3) 的方差下界。又
$$
    R_{mn}=(S+1)\left(2-\frac{S\theta}{AB}\right).
$$
当 $A\ge2$ 时，从 $m$ 改为 $m-1$ 给 $L$ 的概率乘 $A-L$ 再归一，均值变成 $\theta-V/(A-\theta)$。这里 $A-\theta>0$，因 $L=1$ 有正质量。因此
$$
 \begin{aligned}
 R_{mn}-R_{m-1,n}
    &= 2+\frac{S(B-A+1)\theta}{A(A-1)B}
              -\frac{S(S-1)V}{(A-1)B(A-\theta)}\\
    &\ge 2+\frac{S(B-A+1)\theta}{A(A-1)B}
              -\frac{S(S-1)(B-\theta)}{(A-1)B(S-2)}\\
    &\ge \frac{(S-1)(A-2)}{(A-1)(S-2)}\ge0 .
 \end{aligned}
$$
倒数第二步因为第二行随 $\theta$ 递增，故可代下界 $AB/S$。交换两组给出 (5)。

最后将 (1) 的乘积展开。记 $I,J$ 为分别选择 $X,Y$ 的指标集，按
$$
          M_{|I|,|J|}\prod_{i\notin I}a_i\prod_{j\notin J}b_j
$$
归一为概率。由 (5) 首式及每一坐标上的矩对数凸性，这个子集律满足 FKG 格条件。故 (1) 的 Hessian 非对角元非负，它们就是两枚不同指标未被选择的指示之间的协方差，除以相应参数的乘积。

同时，(1) 的全部一阶导数之和是 $R_{|I|,|J|}$ 的均值。确实在原乘积中删去一项求和，对剩余乘积再展开即可。按 (5) 次式，该均值对每个 $a_i,b_j$ 不增，因为导数等于它与一枚未被选择的指示的协方差除以参数。故对称 Hessian 的行和非正。结合非对角元的符号，Hessian 半负定，得到 (1)。
