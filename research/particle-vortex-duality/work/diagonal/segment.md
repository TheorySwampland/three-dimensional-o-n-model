# 固定反项的一整段质量响应和弱耦合齐次导数

**研究推导，待复核。** 取[固定物理质量差](range.md#结论与量词)的 $\kappa,d,\epsilon=d5^{-N}$ 和中心反项 $d_*(N,n)$，物理电荷 $e=e^{-\ell}/\sqrt d$。本页始终在原格距 $\epsilon$ 下读取
$$
   d_*(N,n)+t\epsilon^2,\qquad
          \lambda(t)=\sqrt{1-t/(4\kappa)},\qquad
          \mu=\sqrt{8\kappa}.
$$
$Y$ 是磁通流除以 $e/(2\pi)$，$T^\circ$ 是 $e\epsilon^2\rho^2$ 的中心化测试和的极限。沿每个 $N$ 的中心反项聚值列冻结，再选择连续子列。

## 结论

给定任意 $t_+<4\kappa$，取 $\ell$ 充分大，允许门槛依赖 $t_+$。在整条
$$
                           -\infty<t\le t_+
$$
上，联合连续子列可同时选取，全部紧支光滑测试的各阶混合矩关于 $t$ 在紧集上 $C^\infty$ 收敛。用指定的某个 $t$ 的既有子列时，可继续抽取。所有 $t$ 有共同正隙下界，且下界可加强为 $c\,\lambda(t)$，$c>0$ 与 $t,\ell$ 无关。保留[标量与磁通的联合旋转和局域重构](scalar.md)及[分离非零见证](range.md#结论与量词)。质量微分在固定中心约定下为
$$
         \partial_t\operatorname{cum}_t(X_1,\ldots,X_k)
           =-\frac1{2e}\int_{\mathbb R^3}
                \operatorname{cum}_t(X_1,\ldots,X_k,T(x))\,d^3x,     \tag{1}
$$
用[盒和处方](response.md#结论)，包括接触项。特别
$$
        \widehat C_{T,t}(0)=\frac1{2\kappa}+O(\ell^{-4}).
$$
定义 $T^{[0]}$ 为以 $t=0$ 的层均值扣除常数的场。可把 $t_+$ 先增至包含零再应用。则
$$
       \mathbb E_t T^{[0]}(f)
                  =-\frac1{2e}
                     \left(\int_0^t\widehat C_{T,u}(0)\,du\right)
                       \int_{\mathbb R^3} f .                        \tag{2}
$$

对紧支实测试，在 $t-2e f(x)\le t_+$ 时，有
$$
    \boxed{\qquad
       \log\mathbb E_t e^{T^\circ(f)}
          \le\left(\frac1{4\kappa}+C\ell^{-4}\right)\|f\|_2^2 .
        \qquad}                                                      \tag{3}
$$
因此正测试可取任意正倍数。对固定 $t$ 紧集和固定有界紧支测试，弱耦合极限中有任意固定大小的双边指数矩一致界。[独立自由极限](radial.md#结论)在固定 $t$ 紧集上加强为全阶矩及任意固定实源的矩母函数收敛，极限边缘为
$$
                      2\lambda(t)\phi_{\mu\lambda(t)},\qquad
                               Y_{{\rm P},\lambda(t)} .
$$

最后写 $r=|p|^2$ 及 $\Pi_T(p)=I-pp^\mathsf T/r$。对 $t$ 的任意固定紧区间、任意 $0<\xi<1$，
$$
 \boxed{\quad
   \partial_t\Sigma_{Y,t}(p)
       =\Pi_T(p)\frac{r}{4\kappa(r+\lambda(t)^2)^2}
                              +O_\xi(e^{1-\xi}).
           \quad}                                                    \tag{4}
$$
误差在全部实动量上一致，零动量主项取零。每个固定阶的动量导数也有同阶误差。因此对任意实 $L^2$ 向量测试 $h,g$，令 $B_h^\lambda=(\lambda^2-\Delta)^{-1}\operatorname{curl}h$，有
$$
 \boxed{\quad
   \frac1e\int\operatorname{cum}_t(Y(h),Y(g),T(x))\,d^3x
       =-\frac1{2\kappa}(B_h^\lambda,B_g^\lambda)
                     +O_\xi(e^{1-\xi})\|h\|_2\|g\|_2 .
       \quad}                                                       \tag{5}
$$
特别令 $t=\sigma e^2$ 时，$e^{-2}\partial_\sigma\Sigma_{Y,\sigma e^2}$ 等于 (4) 在相应 $t$ 的值。这里的 $\sigma$ 是原质量平方的系数。

## 停在较细高度

令 $\lambda_{\min}=\sqrt{1-t_+/(4\kappa)}$，必要时先把它减到小于一。给定 $\lambda\ge\lambda_{\min}$，置
$$
 i=\max(0,\lceil\log_5\lambda\rceil),\qquad
 d_i=d5^{-i},\quad b=\lambda d_i,\qquad
 \ell_i=\ell+\tfrac i2\log5 .
$$
$N>i$ 时，先停在原高度 $i$。这时有
$$
      d\min(\lambda_{\min},1/5)\le b\le d,\qquad
      \epsilon'=\lambda\epsilon=b/5^{N-i},\qquad
      e'=e/\sqrt\lambda=e^{-\ell_i}/\sqrt b .
$$
按[高度平移](../gauge/restriction.md#无去除区的递推逐步相同)，原 $\mu_*$ 在此步之前的轨道等于原轨道的前段。因此在 $d_i$ 下它已有一致界。此处只用逐层恒等式，尚未对 $d_i$ 调用末层估计。在这个较短的递推内用[真空参数比较](range.md#比较总作用)，把 $d_i$ 改成 $b$。该证明只用原有界轨道，且 (6) 仅以 $\max(d_i,b)$ 及 $\ell_i$ 控制小量，故不需 $i$ 的上界。现在才对 $b$ 应用[紧区间统一门槛](uniform.md#要用的结论)。因为 $\ell_i\ge\ell$，一次选 $\ell$ 即可。所需粗边长改为 $5^i M$，仍满足原整除性。每个固定 $N$ 只须处理 $i<N$ 的有限个高度，热力学边长终能同时足够大。

将反项读成原格距时，$t=4\kappa(1-\lambda^2)$。各点再有小变化 $2e^2 s/d_i$ 的开邻域，$s$ 在固定小区间。最粗步的共同隙换算为原物理下界 $m/d_i\ge(m/d)\lambda$。用[物理单位换算](range.md#传回层律和物理单位)，零动量的 $T$ 协方差乘子不带额外因子，故[逐层磁化率](response.md#有限差到每点导数)给
$$
            \widehat C_{N,T,t}(0)
                   =1/(2\kappa)+O(\ell_i^{-4}).                     \tag{6}
$$
此处按物理测试体积归一，$N>i$。同样传给连续聚点。

对固定 $t$ 紧区间，$i$ 只取有限多个值。所有模型在细环面都是对同一作用添加 $t\epsilon^2\sum\rho^2/2$，故重叠的参数化处处相等。取稍大的紧区间，固定 $e$ 后可覆盖以有限个上述开邻域。逐个用[共同质量导数证明](response.md#连续场和响应)，其固定中心按层均值导数连接，即得该紧区间的 (1)–(2) 与 $C^\infty$ 共同抽取。用可数穷尽给整个半轴。每个紧区间只需尾部 $N$，故没有对有限 $N$ 声称无限多个停止高度。

## 二阶响应给局部指数矩

先固定 $N$、足够大的环面，写
$$
     p_{N,n}(u)=\frac1{n^3\epsilon^3}\log Z_{N,n}(u),\qquad
     \widetilde T_N(f)=e\epsilon^2\sum_x f_x\rho_x^2 .
$$
按[站点棋盘不等式的证明](response.md#从总压强到小盒)对每个实表 $f$，把每个字母的价格取为同字母常表对数矩除以 $n^3$，得
$$
 \log\mathbb E_t e^{\widetilde T_N(f)-\mathbb E_t\widetilde T_N(f)}
 \le\epsilon^3\sum_x\big[p_{N,n}(t-2e f_x)-p_{N,n}(t)
                                      +2e f_x p'_{N,n}(t)\big].
                                                                    \tag{7}
$$
右端每个括号只需二阶导数的积分。对给定的 $t$ 及有界 $f$，若所有变化后的质量不超过 $t_+$，整个插值段位于一个固定紧区间。取 $N$ 足够大使 (6) 在其上可用。热力学极限中[逐层微分](response.md#有限差到每点导数)给
$$
          p_{N,n}''(u)\longrightarrow
                 \frac1{4e^2}\widehat C_{N,T,u}(0).
$$
等式来自物理体积归一的常表方差。积分内收敛由固定层周期累积量的共同可和界给出。故在层极限，对有限支撑表 (7) 的上界为
$$
                   \big(1/(4\kappa)+C\ell^{-4}\big)
                                      \epsilon^3\sum_x f_x^2 .
$$
无界指数取单调截断即可传递上界。去格距时先用光滑测试，再用保持幅度限制的二阶逼近，得到 (3)。这也允许 $f\in L^2$ 的有界表，先截断支撑。正表还可从下截断其幅度后用 $L^2$ 收敛和 Fatou。

任选位于半轴内部的紧区间。不妨留出质量余量 $c>0$。对任意 $k\ge2$，由 (3) 的两种符号在源幅度 $c/(2e\|f\|_\infty)$ 内作指数 Markov 估计，得到
$$
      \|T^\circ(f)\|_k
           \le C\big(\sqrt k\,\|f\|_2+ e k\,\|f\|_\infty\big).       \tag{8}
$$
具体取源倍率为偏差除以 $2C\|f\|_2^2$ 与允许上限的较小者。两侧尾被高斯尾与尺度 $Ce\|f\|_\infty$ 的指数尾之和控制，积分即得。磁通有共同的次高斯界。于是对于任意固定组有界紧支测试，取实源的任意固定倍数，$\ell$ 足够大后均有一致指数矩。取弱极限即可同时传递各种矩和矩母函数。

当 $t$ 随 $\ell$ 留在紧区间时，先再抽取使 $\lambda\to\lambda_0>0$、$i$ 不变。按[径向块的证明](radial.md#一个辅助网格)，在新单位上继续任意**固定**步的细化时，相应的网格距仍在一个正紧区间，以上门槛证明可重复。对每个固定细化步，移动的网格距趋于正数。各个盒测试与帐篷窗在 $L^2$ 收敛，(3) 的二阶控制和磁通二阶控制允许换成极限网格。增广径向读数保留原胞标号，其矩极限由[块高斯式 (3)](radial.md#一个辅助网格)给出，胞面反射及混合磁化率也按移动窗证明。后续朝向差和谱饱和都在极限网格上做，因而得到参数 $\lambda_0$ 的独立自由律。此论证对任一序列成立，即为紧区间一致的弱耦合结论。

## 齐次响应的精度

在任一固定紧区间，由[两时间窗统一估计](uniform.md#用两只固定时间窗读全动量误差)换回原单位，
$$
      \sup_p\left\|\Sigma_{Y,t}(p)
                        -\frac{r\Pi_T(p)}{r+\lambda(t)^2}\right\|
                           \le C e^2.                               \tag{9}
$$
这个误差的各阶实动量导数也至多 $C_\beta e^2$。可直接用[单流谱积分的 Taylor 界 (2)](../gauge/vector.md#命题)，在新单位下测试
$$
          x\longmapsto
          \partial_p^\beta
                  \frac{|p|^2 I-pp^\mathsf T}{|p|^2+x}.
$$
对于 $x$ 大于共同正下界，函数及所需的 $x$ 导数对 $p$ 一致有界。原单位转换只付固定倍数。

另一方面，用 $Q_z=d(z+[0,1)^3)$ 作统一分块。在两个磁通槽插入分别支于 $Q_u,Q_v$ 的向量窗 $h,g$，在其余 $j$ 个槽插入 $T^\circ(\mathbf1_{Q_{z_k}})$。由 (8)、磁通次高斯性、共同谱隙及[按最大空隙分组](response.md#谱隙去掉大支撑误差)，其累积量绝对值至多
$$
        C_j e^{-c_j\operatorname{diam}\{u,v,z_1,\ldots,z_j\}}
                                            \|h\|_2\|g\|_2 .
$$
这些常数与 $\ell$ 一致。把 $z_k$ 全部求和，仍有 $C_j e^{-c'_j|u-v|}$。由 (1) 作 $j$ 次导数只多 $(2e)^{-j}$。故任意 $L^2$ 测试均可分盒求和，因对固定偏移 $v-u$ 可按 $u$ 用 Cauchy–Schwarz。对全局 $L^2$ 源，(5) 的积分由此绝对收敛。再用[按块共轭](../gauge/momentum.md#实解析性与低动量展开)，给
$$
                   \sup_p\|\partial_p^\beta\partial_t^j
                           \Sigma_{Y,t}(p)\|\le C_{j,\beta} e^{-j}. \tag{10}
$$
为识别微分，可先对紧支测试在 $t$ 上积分导数等式，由连续的乘子代表和一致块界扩到全部测试。下一阶的同一界给块矩阵元在算子范数上的 Lipschitz 控制，因而 (10) 在连续代表上逐点成立。

对 (9) 的差及其固定动量导数，用一个 $j$ 点差分求一阶导数。令 $a=e^{1+2/j}$，这里 $e$ 是物理电荷，在 $t,t+a,\ldots,t+(j-1)a$ 以次数 $j-1$ 的插值多项式取导数。贡献至多 $C_j e^2/a$，由 (10) 给余项 $C_j a^{j-1}e^{-j}$。取 $j>2/\xi$，得到 (4)。最后将 (1) 代入 (4)，以 Parseval 识别 $B_h^\lambda$ 的内积，即是 (5)。

## 质量向负无穷的另一极限

固定原来的 $e$ 及同一连续族，让 $t\to-\infty$，即 $\lambda\to\infty$。使用各自中心化并在**新单位**测量
$$
  \left(\lambda^{3/2}T^\circ_t(f(\lambda\,\cdot)),
               \lambda^{3/2}Y_t(h(\lambda\,\cdot))\right).
$$
则任意有限组光滑紧支窗的联合律及全部矩趋于 $(2\phi_{\mu}(f),Y_{{\rm P},1}(h))$，两者独立。理由是 $b=\lambda d_i$ 在上述紧区间，$\ell_i\to\infty$、$e'\to0$。每个 $t$ 先取连续极限，之后可沿任意 $b$ 收敛子列使用同一网格证明。对新单位的固定实测试，原表幅度至多 $C\lambda^{3/2}$，而到 $t_+$ 的余量为 $4\kappa\lambda^2+O(1)$，故 (3) 在两符号均可用，二阶范数也保持不变。这里的时间次序不允许在固定 $N$ 上无限提高停止高度。
