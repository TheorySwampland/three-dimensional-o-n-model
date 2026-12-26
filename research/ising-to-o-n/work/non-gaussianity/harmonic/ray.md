# 等强星上先削弱叶再削弱根

**研究推导，待复核。** [逐点 Schur 比较的反例](../fock/leaf.md#逐点迭代不能推广)用到了有圈图。[指定删圈点的障碍](../schur/pivot.md#一弱一强)在树上处理的是硬预测的跳跃漂移。下面直接考察一张树上的普通桥衰减核，得到不同的微分反例。所用工具是[树形开路传递](../nullcone/prune.md#从实际时间消去一条边)。

## 结论

取零场单位球面、固定整数 $N\ge3$、$\alpha=N/2$。星形图有根 $o$ 和 $m$ 个叶，边强一律为 $2a$，$a>0$ 任意固定。在一条普通桥上乘
$$
       \exp\{-t\textstyle\sum_{i\ne o}T_i-zT_o\},
            \qquad t,z\ge0 ,
$$
$T_i$ 为各点合计的实际时间。记所得核 $K(z)$，不乘时为单轴协方差的两倍。对每个充分小的 $t>0$，再取充分大的 $m$，有一个实列 $f$，各叶取一，根取负值，使
$$
 \boxed{\qquad
              K(0)(f,o)^2 + K'(0)(f,f)<0 .
         \qquad}                                                    \tag{1}
$$
因此在所有叶已有同一个小剂量以后，不能对所有 $z>0$ 都有
$$
             K(z)\succeq K(0)
             -\frac{z K(0)_{\cdot o} K(0)_{o\cdot}}
                           {1+zK(0)_{oo}} .
$$
该例不否定从无剂量出发、对所有点同时使用的[软势比较](../fock/leaf.md#两种全图命题等价)。也没有在固定点数上令 $t$ 趋零。

## 单条边上的两个变量

记
$$
      F(x)=\sum_{j\ge0}\frac{x^j}{j!(\alpha)_j},
                 \qquad d_j=F^{(j)}(a^2)/F(a^2).
$$
用形式变量 $S$ 定义 $\mathcal I(S^j)=d_j$，令
$$
              R=\frac S{1+tS},\quad
              P(u)=\mathcal I\big(e^{-a^2u(S-R)}\big),\quad
 \begin{aligned}
     Q(u)&=a\mathcal I\big(R e^{-a^2u(S-R)}\big),\\
     W(u)&=a^2\mathcal I\big(R^2 e^{-a^2u(S-R)}\big).
 \end{aligned}
$$
$\mathcal I$ 是线性泛函，不作概率解释。对 $S=0$ 处解析的函数可逐项使用，因为 $0<d_j\le1/(\alpha)_j$。取 $t$ 充分小时，$P$ 在 $[0,1]$ 上一致趋一，且
$P'(u)=-a^2t d_2+O(t^2)$ 一致严格为负。置
$$
        q=Q/P,\qquad D=q^2-W/P,\qquad
         \lambda=-(\log P)'(0)>0,\quad
         H=-(\log P)''(0),\quad E=q'(0).
$$
下标零表示在 $u=0$ 取值。

对叶权一、根权 $b$，有
$$
 K(z)(f,f)
   = m \mathcal I(R)+
       \int_0^1 (1-u)^{\alpha-1} e^{-zu}P(u)^m
                     \big[(b+m q(u))^2-m D(u)\big]\,du .           \tag{2}
$$
核对系数。按所引树形传递，将叶点半径的 Laplace 参数记为 $s$，则在 $S=1/s$ 的记号下，消去叶点的真空对角修正是 $a^2 S$，开路修正是 $a^2 R$。将真空修正平移进根的参数，叶的归一逆变换就是把
$$
                  s^{-\alpha} e^{a^2/s}
$$
在平方半径一处反演并除以 $F(a^2)/\Gamma(\alpha)$。乘 $s^{-j}$ 后给 $d_j$。由此每个叶先结算 $\mathcal I(R)$，传给根一个额外剂量 $a^2(S-R)$ 和一份额外测试 $a R$。根的实际时间 $u$ 有权 $(1-u)^{\alpha-1} e^{-zu}$，同时乘各叶的额外衰减和合计测试的平方。异叶交叉由 $Q$ 给出，同叶平方要用 $W$，故有 $-mD$。这些代数式也可直接在 $|s|>t$ 的反演线上展开，原有 $s^{-\alpha}$ 绝对可积。

## 单边的负行列式

令 $[U,V]=\mathcal I(U)\mathcal I(V)-\mathcal I(UV)$。有
$$
 \begin{aligned}
 D_0&=a^2[R,R],\qquad
 H=a^4[S-R,S-R],\qquad
 E=a^3[R,S-R],\\
 \frac{D_0 H-E^2}{a^6 t^2}
      &\longrightarrow
             (d_1^2-d_2)(d_2^2-d_4)-(d_1d_2-d_3)^2
                      \quad(t\downarrow0).
 \end{aligned}                                                       \tag{3}
$$
由 $S-R=tS^2+O(t^2)$ 即得。该极限对每个 $a$ 严格为负。

确实，单球面场配分 $F(x)$ 的[实根表示](../traceaxis/tilt.md#与普通源相同的交错)给
$$
           F(a^2+x)/F(a^2)=\prod_j(1+\gamma_j x),
                 \qquad \gamma_j>0,\qquad\sum_j\gamma_j<\infty .
$$
因 $F(x)\le e^{2\sqrt x}$ 于正轴，没有指数因子，又 $F$ 非多项式，故有无穷项。记 $p_k=\sum_j\gamma_j^k$。将前四次导数代入，(3) 极限等于
$$
      -2(p_2^3-3p_2 p_4+2p_3^2)
           =-12\sum_{i<j<k}\gamma_i^2\gamma_j^2\gamma_k^2
               -8\sum_{i<j}\gamma_i^3\gamma_j^3<0 .
$$
另外，$d_{j+1}/d_j$ 严格递减，这由各阶导数的对数严格凹得到，每阶导数仍是常数乘参数 $\alpha+j$ 的同类函数。所以 $H>0$ 于充分小的 $t>0$，并且
$$
            \lambda E/H-q_0\ \longrightarrow\
                 a\,\frac{d_1d_4-d_2d_3}{d_2^2-d_4}<0 .             \tag{4}
$$

## 传至根的微分

固定充分小的 $t>0$，取 $b=m(\lambda c-q_0)$。令
$$
      M(u)=(1-u)^{\alpha-1}P(u)^m,\qquad
      p(u)=b+m q(u).
$$
由 (2) 和对根测试取交叉项，(1) 左边等于
$$
       \left(\int_0^1 M p\,du\right)^2
             -\int_0^1 u M (p^2-m D)\,du .
$$
置 $u=v/m$，用
$$
      \log P(u)=-\lambda u-Hu^2/2+O(u^3),\quad
       p(u)=m(\lambda c+E u+O(u^2))
$$
逐项积分。因 $P$ 严格递减且 $P'(0)<0$，可截于 $v\le m^{1/8}$，余项有指数尾。得到
$$
\begin{aligned}
 \int_0^1 M p\,du
  &=c+\frac1m\left(
           \frac{E-cH}{\lambda^2}-\frac{c(\alpha-1)}{\lambda}
                                                 \right)+O(m^{-2}),\\
 \int_0^1 uM(p^2-mD)\,du
  &=c^2+\frac1m\left(
           \frac{4cE-D_0-3c^2H}{\lambda^2}
                 -\frac{2c^2(\alpha-1)}{\lambda}\right)+O(m^{-2}).
\end{aligned}
$$
故
$$
    \lim_{m\to\infty} m\lambda^2
          \big[K(0)(f,o)^2+K'(0)(f,f)\big]
                          =D_0-2cE+c^2 H .
$$
取 $c=E/H$，由 (3) 严格为负，由 (4) 根权也为负，得 (1)。因此在树递推中，若试图逐支保留额外剂量和测试源的联合对数凹性，再在任一新点用这种性质增剂量，单支中的负行列式已能影响实际的微分比较。
