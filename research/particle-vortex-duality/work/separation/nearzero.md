# 零场质量塌缩时，一份正场屏蔽给出热磁的逐半径幂下界

**研究推导，待复核。** 三维最近邻自由 XY，$0<b_R<\beta_\chi$，使用[正场去场盒](cavity.md)相同的 $v_R,X_R,G,g,m,m_T$。取固定 $H_0>0$，$h_0=H_0/(R^3v_R)$。假定
$$
               \mu_R=Rm\longrightarrow0,\qquad
                 R m_T(b_R,h_0)\ge a>0 .                            \tag{1}
$$
不加柱曲率、热单位或临界场假设。对整数 $L\ge2$ 写
$$
        B_R(L)=\max\left(1,\frac1{X_R}
                     \sum_{x\in Q_{2LR}}G(x)\right)\lesssim L^2 .
$$
末式是临界盒和的[滑动红外比较](../../../ising-to-o-n/work/infrared/scale.md)。存在 $c,c'>0$，只依赖 $H_0,a$ 及固定模型常数，使下列逐格距结论成立
$$
 \boxed{\quad
    \frac{g(LR)}{v_R^2}
               \ \ge\ \frac{c}{L^6 B_R(L)^2\log^{14}(2L)}
      \qquad\left(\mu_R\le
              \frac{c'}{L^{3/2}\sqrt{B_R(L)}\,\log(2L)}\right).
       \quad}                                                       \tag{2}
$$
因此任一同列磁聚点在每个固定 $L$ 都有分离二点。其轴核有 $c L^{-10}/\log^{14}(2L)$ 的下界，可见磁质量为零。若极限位移测度总质量有限，分母的 $L^{10}$ 可改为 $L^6$。合并[正质量下的等号](cavity.md)，得到一个统一判别。在 $Rm\to\mu\in[0,\infty)$ 时，只要
$$
              \liminf_R R\,m_T(b_R,h_0)>\mu ,
$$
零场的全部磁极限都有分离非零和 $M=\mu$。未知临界 XY 的哪一条实际温列达到这样的严格增量。

## 只读一个局部正场

用 $M_i(h)$ 表非负纵场中的局部第一色磁化，$K_h$ 表第二色核，允许非齐次表。定义两个函数
$$
    D(x)=\frac{M_0(h_0\sqrt x)}{h_0\sqrt x\, X_R},\qquad
    D_L(x)=\frac{M_0(h_0\sqrt x\,\mathbf1_{Q_{LR}})}
                                    {h_0\sqrt x\, X_R}\qquad(x>0).
$$
由[正场行和及单调性](../../../ising-to-o-n/work/lee/response.md#正场与分离源)
$$
       0\le D(x)-D_L(x)
               \le X_R^{-1}\sum_{y\notin Q_{LR}}K_{h_0\sqrt x}(0,y).
                                                                    \tag{3}
$$
实际上 $D_L$ 只把盒内的横向行和相加，每项都不小于齐次场中的相应项。非负差则由纵向磁化随加场不减。

取 $0<u\le\sqrt x\le1$。由[吸收时钟的场比](../../../ising-to-o-n/work/large-charge/clock.md#事件与质量)和 (1)，$R m_T(b_R,h_0\sqrt x)\ge a u$。横向总和除以 $X_R$ 至多 $C_a u^{-3}$，见[把正场换回原单位 (3)](../mass/probe.md#放回正场单位)。取
$$
                J=C_a'\log(2/u)/u .
$$
用[正场几何尾 (5)](../mass/perpendicular.md#正交场的重叠比较)，在 $Q_{\lfloor JR\rfloor}$ 外的 (3) 右端至多 $C_a u^5$，可通过增大 $C_a'$ 使系数任意小。其余用 $K_h\le G/2$ 和坐标压缩。故
$$
       0\le D(x)-D_L(x)
              \le C J^3 g(LR)/v_R^2 + C_a u^5 .                    \tag{4}
$$

## 全格在李杨边的下界与局部磁化的上界

按[正场端点装箱 (4)–(6)](../mass/probe.md#跟踪屏蔽常数)，有
$$
             D(x)=\int_{[0,1]}\frac{d\lambda(s)}{1-s+xs}.
$$
与该页的测度只差因子 $2/H_0^2$，总量一致有界。若 $C_a\mu_R\le u\le1/4$，则
$$
                  \lambda([1-2u^2,1])
                          \ge c_a\,u^3/\log^6(2/u).                 \tag{5}
$$
这里用到原格李杨边的割线比较，即同页 (5)。

另一方面，由[单点磁化的 Stieltjes 表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，
$$
           D_L(x)=\int\frac{d\rho_L(z)}{1+xz},\qquad
        \|\rho_L\|\le B_R(L),\qquad
        \sup\operatorname{supp}\rho_L\le C_{H_0} L^3 B_R(L).         \tag{6}
$$
最后一式只用局部场的零场方差乘 $h_0^2/2$。其零场均值为零，方差至多 $|Q_{LR}| X_R B_R(L)$。根和支撑都在相应单个格距读取，不需要压强收敛。

## 在两个倍率作高阶差分

令 $k$ 为正整数，在 $x_j=j^2u^2$，$1\le j\le k$，作零点外推，权重为
$$
            c_j=\prod_{i\ne j}\frac{i^2}{i^2-j^2}
                       =2(-1)^{j-1}\frac{(k!)^2}{(k-j)!(k+j)!},
                            \qquad |c_j|\le2 .
$$
对任意函数 $F$ 记
$$
             \mathcal L F=\sum_{j=1}^k c_j[F(x_j)-F(2x_j)] .
$$
对核 $(1+xz)^{-1}$，由局部部分分式展开
$$
       \mathcal L\big((1+xz)^{-1}\big)
          =\prod_{j=1}^k\frac{2x_jz}{1+2x_jz}
                       -\prod_{j=1}^k\frac{x_jz}{1+x_jz}\ge0 .       \tag{7}
$$
确实 $\sum c_j/(1+x_j z)$ 与 $1-\prod x_jz/(1+x_jz)$ 有相同极部，且都在无穷远消失。

对 (5) 中的 $s$ 取 $z=s/(1-s)$，则 $u^2 z\ge1/4$。第一项乘积至少 $\exp(-\sum_{j\ge1}2/j^2)$，第二项除以第一项至多 $1-[2(1+u^2z)]^{-1}$，仅保留第一枚因子的折扣。因此 (7) 乘 $1/(1-s)$ 后至少为 $c/u^2$，在 $s=1$ 按极限理解。由 (5) 得
$$
                          \mathcal L D\ge c_a u/\log^6(2/u).
$$
选
$$
      k=\lceil C_1\log(2L)\rceil,\qquad
         u=\frac{c_1}{k L^{3/2}\sqrt{B_R(L)}} .
$$
取 $c_1$ 足够小，在 (6) 的整个支撑上 $2x_k z\le1$，因而
$$
                   0\le\mathcal L D_L\le 2^{-k}B_R(L).
$$
由于 $1\le B_R(L)\lesssim L^2$，有 $\log(2/u)\asymp\log(2L)$，取 $C_1$ 足够大，上式不超过全格下界的四分之一。条件 (2) 中的 $c'$ 取到能用 (5)，各插值点的平方根均在 $[u,1]$。对 (4) 的绝对误差最多乘 $4k$，其中的 $u^5$ 项可使小于上述下界的四分之一。于是
$$
            \frac{g(LR)}{v_R^2}
                \gtrsim \frac{u}{kJ^3\log^6(2/u)}
                \gtrsim \frac{1}{L^6 B_R(L)^2\log^{14}(2L)}.
$$
这证得 (2)。有限总质量的聚点上，每个固定 $L$ 的盒内质量上极限可由一个稍大闭盒的极限质量上盖，故常数与 $L$ 无关。分离核的指数率为零也可直接由两小磁窗的正积分和位置下夹读出，未假定全空间协方差可积。

## 正质量判据只看极限协方差的一个矩

在 (4) 里不以 $C J^3 g(LR)/v_R^2$ 放大近处余项，保留完整零场和。同一求和给
$$
        \frac1{X_R}\sum_{LR<|z|_\infty\le JR} G(z)
              \gtrsim \frac{1}{L^{3/2}\sqrt{B_R(L)}\log^8(2L)} .
                                                                    \tag{8}
$$
若 $\nu_R=X_R^{-1}\sum_z G(z)\delta_{z/R}$ 有局部弱极限 $\nu$ 且 $\nu$ 总质量有限，先固定 $L$，$B_R(L)$ 的上极限一致有界，$J$ 的上极限为 $O(L^{3/2}\log^2(2L))$。把 (8) 的区域嵌入稍大的固定闭环带再送格距，得到
$$
     \nu\{z:L\le |z|_\infty\le C L^{3/2}\log^2(2L)\}
                           \ge c L^{-3/2}/\log^8(2L).
$$
因此在某个正场的 $\liminf Rm_T>0$ 假设下，
$$
         \liminf_R Rm>0
           \quad\Longleftrightarrow\quad
      \int (1+|z|)^{3/2+\epsilon}\,d\nu(z)<\infty
                  \quad\text{对某个 }\epsilon>0 .
$$
必要性用零场真实几何尾和 $\chi\lesssim X_R$。充分性只须在反例子列 $Rm\to0$ 上用刚才的下界。特别不需要未取极限的原格矩一致有界；任一有限二阶矩的极限就足够。
