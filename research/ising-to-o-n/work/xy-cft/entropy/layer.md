# 仅隔一格的条件互信息判定全部真面预测

取[单侧 Fisher 损失](drop.md)中的三维临界自由 XY，假定标准柱曲率一致有界。$X$ 为位于负侧、距零层正比例 $R$ 的有界盒真角，$U$ 由 $X$ 经任意私有通道给出，$Z_j$ 为坐标 $j$ 的整张真实格层。记
$$
          b=R\,I(X:Z_0\mid U,Z_1),\qquad
          a=E\|P(X\mid U,Z_0)-P(X\mid U)\|_1 .
$$
范数是总变差质量。则以[低似然命中](avoid.md)的 $\beta>0$，有
$$
   \boxed{\qquad
          b\le C (a+R^{-1})^{1/4},\qquad
          a\le C\exp[-c\min(R,\log^+(1/b))^\beta] .
       \qquad}                                                       \tag{1}
$$
$R$ 有界时可增大常数。这里真的同时给出两张相邻整层，不需要对两个位置下的似然取差商。$X$ 到两层的距离仍正比例于 $R$。

## 一项熵差

沿用[一步转移](drop.md#后验与一步转移)的记号，$K_j,k_j$ 分别为 $(X,Z_j),(U,Z_j)$ 联合密度，真实边缘积下取值。$d q_*=d\nu_u(x)d\mu(u)d\pi(z)$，$\nu_u=P(X\mid U=u)$，$\pi$ 为整层边缘，$\rho_j=K_j/k_j$。下标零可省略。由格点 Markov 性，给定 $Z_0$ 后再给 $Z_1$ 不更新后验。因此
$$
        b/R=I(X:Z_0\mid U)-I(X:Z_1\mid U)
            =\int (K-K_1)\log\rho\,dq_*
                  -D(P_1\Vert P_0)+D(\bar P_1\Vert\bar P_0).
$$
最后两项之和非正，因为 $(U,Z_i)$ 由 $(X,Z_i)$ 按同一通道生成。由[位移二次界](step.md#一格平移)，
$$
              b\le C\left(\int (K+K_1)|\log\rho|^2dq_*\right)^{1/2}.
$$
$|\log\rho|$ 在 $(K+K_1)dq_*$ 下有一致六阶矩，事实上 $K,k$ 在独立参考下有[全部对数矩](half.md)，再用[超一次矩](nearly.md)即可。且
$$
  \int K\min(1,|\log\rho|)\,dq_*\le C\int|K-k|dq_*=C a,\qquad
   \int |K_1-K|\,dq_*\le C/R .
$$
因而上述二阶矩至多为 $C (a+R^{-1})^{1/2}$，小值用一次截断，大值用 Cauchy。得 (1) 首式。

## 从一个中间层作两份后验

对每个 $u,z$ 置 $g(u,z)=\sqrt{\rho(\cdot,u,z)}$，$g_1$ 同样取下标一。它们是 $L^2(\nu_u)$ 的单位向量。在辅助试验中，令 $U$ 以 $\mu$ 抽取，独立取 $Z_0,Z_1,Z_2$ 的真实平稳链。由条件相对熵上盖条件 Hellinger 距离平方，
$$
                 E k(U,Z_0)\|g(U,Z_0)-g_1(U,Z_1)\|_2^2\le b/R .
$$
在给定 $Z_1$ 后 $Z_0,Z_2$ 独立同分布，故
$$
        R E\!\left[\min(k(U,Z_0),k(U,Z_2))
                      \|g(U,Z_0)-g(U,Z_2)\|_2^2\right]\le4b.        \tag{2}
$$
此处向量维数不出现。按[舍弃低值转移](avoid.md#一次删去低值转移)改用 $T^2$ 的可逆链，在两端 $k\ge e^{-t}$ 时只需把 (2) 的权换成 $e^{-t}$。偶数 $l\le BR$，$B\ge1$，于是
$$
           E\|g(U,Z_0)-g(U,Z_l)\|_2^2
                    \le C B(e^t b+e^{-c\min(t,R)^\beta}).            \tag{3}
$$
偶时刻的命中概率可直接用全部时刻上界。取 $S=\min(R,\log^+(1/b))$，$t=S/2$，$l$ 为 $\lfloor BR\rfloor$ 附近的偶数。由[带权回到原预测 (7)](drop.md#从权重回到真实整层)的最后几步，开方差变成普通密度差，乘 $k(U,Z_l)$ 后作 Hölder，有
$$
          \int |T^l K-\rho\,T^l k|dq_*
                  \le C(B e^{-c S^\beta})^{1/3}.
$$
两项 $T^lK,T^lk$ 与常数一的一阶距离至多 $C B^{-d}$，$d>1/2$，由远半空间混合。取 $B=e^{c' S^\beta}$，再用 $k$ 的超一次矩即得 (1) 次式。

## 逐点的真实条件读数

在零层选任意确定枚举，写 $V_i$ 为第 $i$ 个真角、$V_{<i}$ 为此前的真角，$\theta_i$ 为角坐标。置 $\mathscr F_i=\sigma(U,Z_1,V_{<i})$。则
$$
       b\asymp R\sum_{i\ge1}\sum_{m\ge1}
            E\left| E[e^{\mathrm i m\theta_i}\mid X,\mathscr F_i]
                         -E[e^{\mathrm i m\theta_i}\mid\mathscr F_i]
               \right|^2 .                                          \tag{4}
$$
确实按链式法则先在有限前段展开，递增到整层。两项预测都未给第 $i$ 个点，给定其余所有真角及私有随机数后单点 Gibbs 密度对 Haar 在固定正上下界之间，混合也保持。故每个相对熵与单点密度的平方差相当，Parseval 得 (4)。给定零层其余真角时可先积分此点，局部场模长不超过 $6\beta_\chi$，高频均值也可以 Bessel 函数界控制。公式本身不需要先决定截断位置。

对内盒中固定磁窗的递增有限分箱 $U_h$，若另有非零全格距极限，由[单侧判据](drop.md#磁窗的单侧判据)，[真盒压缩 (P)](grid.md)等价于
$$
                   \lim_{h\to\infty}\limsup_{R\to\infty}
                          R I(X:Z_0\mid U_h,Z_1)=0 .                 \tag{5}
$$
也可令 $U_h$ 为本盒精度趋于无穷的高斯磁表。关键只需 $o(1/R)$ 的一格平均增量。单由固定比例间隔的有界互信息看不出这个小量；即使 $U$ 平凡，(1) 首式也只给增量 $O(1/R)$。
