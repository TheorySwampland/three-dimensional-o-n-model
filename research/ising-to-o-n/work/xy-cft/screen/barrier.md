# 正转移的低密度集合命中界

**研究推导，待复核。** 以下只用平稳可逆 Markov 链及其一步算子的正半定性。状态空间、核与附加读数均可沿序列变化。目的是从**一个确定距离**上的带权能量，传到长为整个距离的无权运动。不能只把每一步的低密度例外概率乘上步数。

## 非负两端的小量传播

令 $K$ 是概率空间 $(E,\pi)$ 上的 Markov 算子，在实 $L^2(\pi)$ 上自伴且谱在 $[0,1]$ 内。取 $n\to\infty$，$f,g\ge0$ 的二阶范数有共同上界。则
$$
             \langle g,K^n f\rangle\to0
        \quad\Longrightarrow\quad
             \sup_{cn\le j\le Cn}\langle g,K^j f\rangle\to0
                      \quad(0<c<C<\infty).                           \tag{1}
$$
先取 $j=\lfloor sn\rfloor$，$0<s<1/2$。令 $u=K^j f$、$v=K^j g$、$h=\min(u,v)$。若 $\langle u,v\rangle$ 沿子列有正下界，则 $\|h\|_2$ 也有正下界，因为 $uv\le h(u+v)$。按 Markov 核表示的差分平方和及谱演算，
$$
     \langle h,(1-K)h\rangle
        \le \langle u,(1-K)u\rangle+\langle v,(1-K)v\rangle
        \le C_s/n .
$$
因此由谱测度上的 Jensen，
$$
       \langle g,K^n f\rangle
         \ge \langle h,K^{n-2j}h\rangle
         \ge \|h\|_2^2\left(1-\frac{C_s}{n\|h\|_2^2}\right)^{n-2j},
$$
矛盾。第一步使用整数次转移的保序性。故在实区间 $(0,1)$ 上，$\langle g,K^{nz} f\rangle\to0$，其中取整误差由谱演算至多 $O_z(1/n)$。右半平面上这些函数全纯一致有界，零谱点的幂取零，故由正规族和唯一性定理得 (1)。没有要求分数次幂保序。

## 低密度集在整段上的可达性

取双向平稳链 $(X_j)_{j\in\mathbb Z}$。现令 $f\ge0$ 沿各空间在 $L^1$ 一致可积，$u=K^n f$。对每个固定 $C<\infty$，
$$
        \boxed{\quad
        \lim_{\delta\downarrow0}\limsup_{n\to\infty}
          E_\pi\left[u(X_0)\,;\ \min_{0\le j\le Cn}u(X_j)\le\delta\right]=0 .
        \quad}                                                        \tag{2}
$$
只需先证 $0\le f\le M$。一般情形用 $f\wedge M$，因其转移值不超过 $u$，命中事件只会放大，误差至多为截断尾的积分。

沿任意 $\delta_n\downarrow0$ 令 $D=\{u\le\delta_n\}$，$N=\lceil Cn\rceil$，$\tau=\inf\{j\ge0:X_j\in D\}$。令 $\sigma$ 是 $\tau\le N$ 时 $X_\tau$ 的未归一分布相对 $\pi$ 的密度，故 $\sigma$ 支于 $D$，积分至多一，$\sigma\le N+1$。对 $m\ge1$ 有
$$
            \sum_{i=1}^m K^i\sigma\le N+m+1 .
$$
事实上左侧对任意非负测试的积分，是在命中后再读 $m$ 个时刻的未归一均值，至多为平稳路径前 $N+m+1$ 个时刻的总和。由谱在 $[0,1]$，当 $m=\lfloor n/4\rfloor$ 时，
$$
             \|K^m\sigma\|_2
                   \le \left\|m^{-1}\sum_{i=1}^mK^i\sigma\right\|_2
                   \le C' .
$$
而 $\langle K^m\sigma,K^{n-m} f\rangle\le\delta_n$。按 (1)，
$$
              \sup_{n\le j\le N+n}\int K^j f\,\sigma\,d\pi\to0 .
$$
还可把上确界移到积分内。写 $\partial=K-1$，对 $r=1,2$、$j\ge n$，
$$
     \int |\partial^r K^j f|\,\sigma\,d\pi
         \le\langle K^m\sigma,|\partial^r K^{j-m}f|\rangle
         \le C_r n^{-r}.
$$
故一阶差分绝对值的最大值对 $\sigma\,d\pi$ 积分至多 $C/n$，只要固定起点再相加二阶差分。先在上述区间取步长 $\lfloor\eta n\rfloor$ 的有限网格，然后以这一最大值补齐并送 $\eta\downarrow0$，即有
$$
                     \int\sup_{n\le j\le N+n}K^j f\,\sigma\,d\pi\to0 .
$$

最后，事件 $A=\{\tau\le N\}$ 对整段 $[0,N]$ 反向不变。平稳性、可逆性和命中后的 Markov 性给
$$
 \begin{aligned}
          E_\pi[u(X_0)\,;A]
          &=E_\pi[f(X_{-n})\,;A]=E_\pi[f(X_{N+n})\,;A]\\
          &=E_\pi[(K^{N+n-\tau} f)(X_\tau)\,;A]
                \le\int\sup_{n\le j\le N+n}K^j f\,\sigma\,d\pi .
 \end{aligned}
$$
于是 (2) 成立。

## 只在两端密度均足够大时测能量

设 $u\,d\pi$ 为概率。还设 $d\pi$ 对 $u\,d\pi$ 一致绝对连续，即沿序列 $u$ 概率趋零的事件有 $\pi$ 概率趋零。令 $0\le h\le1$ 可沿序列改变。若对每个固定 $\delta>0$，
$$
             n E_\pi\!\left[(h(X_1)-h(X_0))^2\,;\
                       u(X_1),u(X_0)>\delta\right]\to0,            \tag{3}
$$
则
$$
                \sup_{0\le j\le Cn}
                     E_\pi[(h(X_j)-h(X_0))^2]\to0                    \tag{4}
$$
对每个 $C$ 成立。

事实上，起点由 $\pi$ 改成 $u\,d\pi$ 时其余路径的条件核不变，反向一致绝对连续性也适用于全部路径。故 (2) 给出在 $\pi$ 下命中 $\{u\le\delta\}$ 的同样双极限。将出入该集的每次转移换成停在原地，集内也原地不动。新核仍自伴平稳，其一步平方差恰为 (3) 中的期望。对任意自伴 Markov 核的平稳链，$j$ 步平方差至多为一步的 $j$ 倍，由 $1-t^j\le j(1-t)$ 在 $[-1,1]$ 成立即得。原链与此链在命中前可取相同路径，故先用 (3) 再用 (2) 即证 (4)。

上述三式也容许在状态中加入保持不变的参数 $w$。用 $K\otimes{\rm Id}$ 作转移、$\pi\otimes\mu$ 作初始律即可。$h$ 与 $u$ 均可同时依赖 $w$。
