# 有限非负秩与逐首段比较的界限

**研究推导，待复核。** 沿用[三条腿同面](transfer.md)和[实际首达权](cost.md)的有限图、镜面和配对。

## 非负秩

若从 $L$ 到 $S$ 的割矩阵 $T$ 有分解
$$
       T_{is}=\sum_{\ell=1}^r d_{i\ell}v_{\ell s},\qquad d,v\ge0 ,
$$
则
$$
  \boxed{\qquad \|A_-\|_2^2\le r\,M_3,\qquad
               F^2\le r\,g_b M_3 .\qquad}                        \tag{1}
$$
只需要对 $a$ 所在左内连通分量的割边作上述分解。耦合可任意大，出口点数不受限制。

先从 $a$ 读到首次触面，最后一步的起点记为 $i$。将首段测度中的 $T_{is}$ 替换为 $d_{i\ell}$，去掉最后一步终点，所得权记为 $d\omega_{a,\ell}(\gamma)$。最后一步不在面上配对，因此余半径不依赖于该终点。令
$$
 V_\ell(Y)=\sum_s v_{\ell s}Y_s,\qquad
 f_\ell(Y)=\int p_x^2 r_\gamma(Y)
                \mathbb E^\gamma[z_x^2\mid S]\,d\omega_{a,\ell}(\gamma).
$$
于是
$$
       A_+=\sum_\ell f_\ell V_\ell,\qquad
       A_-=\sum_\ell f_\ell\bar V_\ell .
$$
记 $D_{\ell j}=\mathbb E[f_\ell V_\ell\overline{f_j V_j}]$。每一项非负，因按两份首段展开时是在同时削弱的全图上读非负的字期望，乘配分比。故
$$
   \|A_-\|_2^2
          \le\left(\sum_\ell\sqrt{D_{\ell\ell}}\right)^2
          \le r\sum_\ell D_{\ell\ell}
          \le r\sum_{\ell,j}D_{\ell j}= r M_3 .
$$
这也保留第一个上界，可以在各分解间取下确界。秩一时两个向量的模逐角相同。一般的差为
$$
    \|A_-\|_2^2-M_3
       =4\sum_{\ell<j}\mathbb E\!\left[
           \operatorname{Im}(f_\ell\bar f_j)
                         \operatorname{Im}(V_\ell\bar V_j)\right].
$$
因而统一换向的困难来自不同出口之间的交叉项。

## 单条首段的方向可以反过来

考虑把起点 $a$ 的同一条真实首段代入
$$
 \begin{aligned}
      F&=\sum_s\int_{\gamma\to s}\rho_\gamma
                   p_x^2 C^\gamma(2x-s-b)\,d\omega_a(\gamma),\\
      C(2x'-a-b)&=\sum_s\int_{\gamma\to s}\rho_\gamma
                         C^\gamma(2x'-s-b)\,d\omega_a(\gamma).
 \end{aligned}                                                      \tag{2}
$$
第二式自动触面。这两个被积函数**不能逐条按从上到下不减排列**。以下构造中，严格反向的首段有正测度。这不否定积分后的比较，也没有排除逐项付更大的常数。

令 $S=\{s,t\}$，$L$ 里有 $v,x,a,b'$，依次加边
$$
         s-v,\quad v-x,\quad x-t,\quad v-a,\quad a-t,\quad s-b'.
$$
右侧完全反射，各边作用均为 $\beta\cos(\theta_i-\theta_j)$，$\beta$ 充分大。取 $\gamma$ 按 $a\to v\to s$，先令 $p_a=0,\ p_v=1$，其它点不动。此时 $a$ 脱离图。$b$ 是 $s$ 的叶点，条件积分使 (2) 的两读数各带同一个严格正因子 $I_1(\beta)/I_0(\beta)$，只须比较 $C^\gamma(2x-2s)$ 与 $C^\gamma(2x'-2s)$。

固定 $s$ 的角为零，取每边单位电导。设 $R_{us}$ 是有效电阻，则
$$
              C^\gamma(2u-2s)=1-\frac{2R_{us}}{\beta}
                                         +o(\beta^{-1}).             \tag{3}
$$
具体地，在 $s$ 所在有限连通分量上，权的唯一最大点是全零角，负对数除以 $\beta$ 的 Hessian 是以 $s$ 接地的图 Laplace 矩阵。小邻域内用该正定二次型控制，邻域外有严格能隙。作 $\theta=\beta^{-1/2}\phi$ 后对 $\beta(1-\cos(2\theta_u))$ 用支配收敛，极限为二倍接地高斯方差，得到 (3)。

去掉叶点并先忽略 $a'$ 的两条边，余图为依次以 $s,v',x',t,x,v$ 编号 $0,\ldots,5$ 的六边形。其接地 Green 矩阵为
$$
                D_{ij}=\min(i,j)-ij/6 .
$$
原先 $D_{44}=D_{22}$。恢复 $a'$ 等价于在 $1,3$ 之间加电导 $1/2$，故第 $j$ 个对角元的下降量为
$$
              \frac{(D_{1j}-D_{3j})^2}{2+4/3}.
$$
$j=4$ 时分子 $4/9$，$j=2$ 时分子 $1/9$。于是 $R_{x's}-R_{xs}=1/10$，所以
$$
          C^\gamma(2x-2s)-C^\gamma(2x'-2s)
                            =\frac1{5\beta}+o(\beta^{-1})>0 .
$$
固定一个合格的有限 $\beta$，由连续性，$p_a>0$ 足够小、$p_v<1$ 足够接近一时仍然成立。两处各读一次的半径积分在此开集上有正密度，因而确有正测度的实际首段得到严格反向读数。
