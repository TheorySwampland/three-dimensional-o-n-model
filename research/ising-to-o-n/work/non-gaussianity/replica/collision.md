# 两条布朗极限路径相交时两枚同色开块相同

**研究推导，待复核。** 取三维最近邻球面模型、$N=3$、周期磁化率端点 $\beta_*$、W 和可积牛顿纪录。先取偶周期热力学极限，再送格距。下述推导允许 $b_R/g_R\to0$，不假定在同一格点直接接触的定标时间有正极限。

## 结论

以光滑紧支非负磁窗 $f,g,a,b$，取有编号配对的两条同图普通桥 $\gamma:f\to g,\ \omega:a\to b$，全都用实色 $X$。在实色边重数图上同时[补开 FK 边](../reconnect/local.md#两个不同局部块通过盒外连通)。记 $D_R$ 为两条桥在不同的全图 $X$ 开块中的指示。用真实时间和格步线性插值。两桥连同时长在极限中有[两条独立布朗桥](../saturation/zero.md#牛顿平台)的未归一乘积律 $\mathcal B_{fg}\otimes\mathcal B_{ab}$，其中
$$
   \mathcal B_{fg}(F)=\frac1\alpha\int f(x)\,dx
         \int_0^\infty\mathbb E_x[g(B_t)F(B_{[0,t]})]\,dt,\qquad
   \operatorname{gen}(B)=\Delta/(4\pi\alpha),\quad \alpha=1/\sqrt2 .
$$
在任何再保留 $D_R\to D$ 的联合极限上，
$$
    \boxed{\qquad
          D=1\quad\Longrightarrow\quad
          \operatorname{range}(\gamma)\cap
                           \operatorname{range}(\omega)=\varnothing
                  \quad\text{几乎处处}.
         \qquad}                                                   \tag{1}
$$
这里的开块关系可以由两条路以外的边实现。(1) 未推出这两条格路本身相交。对不同轴各自的开边也未给出同一结论。

## 有另一条带标记的桥时换色

用 $L_\omega$ 表第二条路径的时间占用。在[保留整条桥的静态独立](marked.md)中，以 $\mu_{fg}$ 记只取第一条桥并保留它所选的全图块 $c$ 的联合极限。记
$$
         \beta_{c,\gamma}(x)=G a(x)-G\rho_{c,\gamma;a}(x)
$$
为所引页 (5) 中其它块给出的条件二点密度。对任意有界非负连续路径测试 $H(\gamma)$ 和非负光滑紧支窗 $w$，有
$$
 \boxed{\quad
     \int D H(\gamma)L_\omega(w)\,d\Pi
           \le \alpha\int H(\gamma)\int w(x)(G b)(x)
                              \beta_{c,\gamma}(x)\,dx\,d\mu_{fg}.
       \quad}                                                      \tag{2}
$$
$\Pi$ 记结论中的联合极限。给定这一子列可以再取单桥及磁块的共同聚点，无须假定在两桥律下给定第一条桥后第二条桥仍有任何有限格距独立性。

确实在 $\omega$ 的一次停留中途[将后段从 $X$ 改为 $Y$](trace.md#在一次停留中途换色)。第一条桥及其各次停留保持不变。$X$ 的正重数边、绝对值及补开的边都只减，所以若原来两块不同，则改色后的两条 $X$ 路仍在不同块。这两条路现有端点 $f,g$ 及 $a,i$，$i$ 是切口，另有 $Y$ 路 $i\to b$。保留改色后两枚 $X$ 块不同的限制，上控原测度。这一步的时间切口系数是一，定标后切口权为 $w(i/R)/m_R$。

给定混色图的全部绝对值及开边。两枚 $X$ 块不同的指示已迫使这四枚 $X$ 外腿按指定方式配对。于是只在含 $f,g$ 的块内保留第一条路径标记，按[逐块条件抽取](marked.md#冻结的整块也可以附上路径标记)，其条件律与单桥选块后相同。以 $d$ 记另一枚全图 $X$ 块、$E$ 记 $Y$ 块，所得上界就是
$$
         \int H(\gamma)\sum_{d\ne c,E}
                    d(a)v_E(b)L^{XY}_{dE}(w)\,d\mu_{fg,R}.
$$
这里 $L^{XY}$ 是[真实格点交量](../reconnect/sign.md#两轴的独立符号)，额外的 $Y$ 开边按给定真实自旋的原条件律补开。按该页 (1) 可将其换为
$$
                \alpha\int w(x)d(\eta_{\epsilon,x})
                                      v_E(\eta_{\epsilon,x})\,dx .
$$
误差先送格距再送 $\epsilon$ 到零。确实在原图上对第一块求和后，误差期望至多是交量误差表的平方和开根乘
$$
       \|H\|_\infty \sum_c c(f)c(g)
              \Big(\sum_d d(a)^2\,\sum_E v_E(b)^2\Big)^{1/2}
$$
的期望，后者作为乘子有共同二阶界。

固定 $\epsilon$，对 $E$ 求和即能换回真实的 $Y(b)Y(\eta_{\epsilon,x})$，因为 $H$ 的条件抽取只读第一块。按[整条桥的静态独立 (1)](marked.md#结论)取格距极限，这两根腿给 $(G b,\eta_{\epsilon,x})$；其余 $X$ 块的和在给定 $c,\gamma$ 后给 $(\beta_{c,\gamma},\eta_{\epsilon,x})$。固定窗的高矩、[小块平方和](../reconnect/sign.md#任意小团簇的总贡献)及紧中心积分保证这些乘积可取限。用 $0\le\beta_{c,\gamma}\le G a$ 送 $\epsilon$ 到零即得 (2)，左边取限只需路径收敛及紧支时间高矩。

## 在路径时间取点处磁化全失

断言
$$
               \beta_{c,\gamma}(x)=0
                          \quad L_\gamma\text{ 几乎处处}
                          \quad(\mu_{fg}\text{ 几乎处处}).           \tag{3}
$$
[已知的取等](marked.md#冻结的整块也可以附上路径标记)只在 $c$ 几乎处处。为传到 $L_\gamma$，取 $r_j=2^{-j}$。对 $\mu_{fg}(d\cdot)L_\gamma(dx)$ 几乎每个样本与位置，在某个 $\delta>0$ 下有正上密度的 $j$ 满足
$$
                          c(B_{r_j}(x))\ge\delta r_j^{5/2}.
$$
确实在任意紧盒上用[沿桥下尾 (5)](slice.md#按实际时间读局部磁质量)第一行，对失败指示取前 $n$ 项平均，按 Fatou 控制其下极限的积分，送 $\delta\downarrow0$ 即得。

在这些档上令 $\sigma_j$ 为 $c$ 限制到该球以后归一的概率。用[所有小盒的磁质量上界](../reconnect/local.md#每一枚全图块的局部弱极限)，在稍大紧盒对所有小半径有 $c(B_r(z))\le C r^{5/2}\sqrt{1+|\log r|}$，$C$ 可依赖样本。按绕 $z$ 的二进球壳积分，得
$$
                        \|G\sigma_j\|_\infty
                                 \le C_\delta\sqrt{j}/r_j .
$$
以下用一个同样适用于较宽上界 $C j/r_j$ 的论证。设 $G\rho\le m$，$m$ 连续，$G\rho=m$ 在 $\sigma_j$ 几乎处处。因 $G\rho(x)<\infty$，
$$
                 \sum_{j\ge1} \rho(B_{2r_j}(x))/r_j<\infty .
$$
具有正上密度的自然数子集上调和级数发散，故可在这些档中取子列使 $j\rho(B_{2r_j}(x))/r_j\to0$。对 $G\rho$ 作 $\sigma_j$ 平均时，内球的贡献至多是这一量的常数倍；球外的核由 $2G(x-z)$ 支配，逐点趋于 $G(x-z)$。于是 $G\rho(x)=m(x)$。取 $m=G a$、$\rho=\rho_{c,\gamma;a}$，即得 (3)。

令 $\eta_l$ 为光滑径向非负紧支近似单位。由 (2)–(3)，有
$$
       \lim_{l\downarrow0}
       \int D \iint\eta_l(x-y)L_\gamma(dx)L_\omega(dy)\,d\Pi=0 .
                                                                    \tag{4}
$$
确实 (2) 可用 $w=\eta_l*L_\gamma$，先对两个空间变量截到紧区，近似为非负分离和，再截断路径积分；用正测度的单调类论证也一样。因为 $G\rho$ 的径向平均逐点趋于该势本身，(3) 使右边趋零。支配可用 $C(1+|x|)^{-2}$ 对 $L_\gamma(dx)$ 积分，其期望有限，因 $\mathbb E_{\mathcal B_{fg}}L_\gamma(dx)=\alpha Gf(x)Gg(x)\,dx$。

## 穿过一条固定的典型布朗轨迹必受大势杀死

为从 (4) 得到实际的路径不交，下文单独证明一件关于布朗运动的事，避免把相交事件直接替换成局部时间非零事件。固定 $\mathcal B_{fg}$ 下几乎每一条路径 $\gamma$，写 $K=\operatorname{range}(\gamma)$，$\mu=L_\gamma$，$\mu_l=\eta_l*\mu$。则
$$
       \lim_{\lambda\to\infty}\limsup_{l\downarrow0}
          \int \mathbf1_{\{\operatorname{range}(\omega)\cap K
                          \ne\varnothing\}}
            e^{-\lambda L_\omega(\mu_l)}\,d\mathcal B_{ab}=0 .      \tag{5}
$$

先记录路径的两个同时上界。在每个有界时间段上，布朗运动几乎处处有
$$
 \begin{aligned}
       |\gamma_s-\gamma_t|
         &\le C\sqrt{|s-t|\log(2/|s-t|)},\\
              \sup_z\mu(B_r(z))&\le C r^2\log(2/r)
 \end{aligned}                                                       \tag{6}
$$
对所有充分小的时间差及半径成立。首式由二进时间网格的高斯尾求和及嵌套逼近得到。第二式对每个固定球可把时间积分延至无穷。牛顿核在球中积分的上确界至多 $C r^2$，时间排序后第 $k$ 次矩至多 $k!(C r^2)^k$。由指数尾对每个紧盒中二进格的 $O(r^{-3})$ 个放大球求和即得，布朗路径在有界时间段留在某个紧盒。两项在按终端窗与时长取权后仍几乎处处成立。

对任意 $x\in K$ 及所有充分大的 $j$，由 (6) 首式可在相应访问时刻向前或向后取长 $c_0 r_j^2/j$ 的一段，整段在 $B_{r_j}(x)$ 内。其占用归一为 $\sigma_j$，则 $\sigma_j\ll\mu$ 且
$$
                     \|G\sigma_j\|_\infty\le C j/r_j .
$$
确实对未归一的这段时间，在半径 $r_j/j$ 内用 (6) 第二式按壳积分得 $C r_j$，其外用时长乘 $j/r_j$ 也至多 $C r_j$，再作归一。

从 $y$ 出发置
$$
      u_{\lambda,l}(y)=\frac1\alpha\mathbb E_y\int_0^\infty
            b(B_t)e^{-\lambda\int_0^t\mu_l(B_s)\,ds}\,dt .
$$
按指数的第一次积分展开并用 Markov 性，
$$
      0\le u_{\lambda,l}\le G b,\qquad
              u_{\lambda,l}=G b-\alpha\lambda G(\mu_l u_{\lambda,l}).
                                                                    \tag{7}
$$
固定 $\lambda$，则 $u_{\lambda,l}$ 随 $l\downarrow0$ 在各紧区一致收敛到满足
$$
              u_\lambda=G b-\alpha\lambda G(u_\lambda\mu)
$$
的连续函数。确实 (6) 第二式对 $\mu_l(y)\,dy$ 也一致成立，因为这里只平均平移。因此 $\int_{|y-z|\le r}G(y-z)\mu_l(z)\,dz$ 一致至多 $C r\log(2/r)$。截断核即可由 (7) 得等度连续及极限方程。解唯一，因为两解之差 $v$ 满足 $v=-\alpha\lambda G(v\mu)$，乘 $v\,d\mu$ 积分后由牛顿能量非负得 $v=0$ 于 $\mu$ 几乎处处，继而处处。

在 $\lambda\uparrow\infty$ 时这些 $u_\lambda$ 逐点不增，极限记 $u_\infty$。正测度 $\rho_\lambda=\alpha\lambda u_\lambda\mu$ 支于 $K$，其势不超过 $G b$，故总质量不超过 $\int b$，取大球壳平均即可。于是 $u_\infty=0$ 于 $\mu$ 几乎处处。取弱收敛子列 $\rho_\lambda\to\rho_\infty$，得
$$
                 G b-u_\infty=G\rho_\infty
                    \quad\text{处处}.
$$
等号先按分布成立。对固定球面中心取半径 $r$ 的均值，核变为连续有界的 $\min(G,1/r)$。令 $r\downarrow0$，对 $G\rho_\lambda$ 的球均值可交换两次递增极限，故等号在每点成立。

用上节的平均取等论证，这次在每个 $x\in K$ 都能用 (6) 后构造的 $\sigma_j$，得到 $G\rho_\infty(x)=G b(x)$，即 $u_\infty(x)=0$。在 $K$ 上由连续函数逐次降到零，收敛一致。按第二条路首次命中 $K$ 的时刻用强 Markov 性，命中前的指数因子至多为一，所以 (5) 左边所用积分至多为
$\|a\|_1\sup_K u_{\lambda,l}$。先送 $l$ 再送 $\lambda$，即得 (5)。

最后在 $\Pi$ 下，记相交事件为 $E$，(4) 中的双积分为 $I_l$。则
$$
            \int D\mathbf1_E\,d\Pi
               \le \lambda\int D I_l\,d\Pi
                     +\int \mathbf1_E e^{-\lambda I_l}\,
                                 d\mathcal B_{fg}\,d\mathcal B_{ab}.
$$
第二项只用了两条轨迹的边缘是乘积。按固定 $\gamma$ 用 (5)，积分受两份总质量控制。由 (4)–(5) 先送 $l$，再送 $\lambda$，即得 (1)。
