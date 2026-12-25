# 任意一批符号在普通桥扣量前后的熵

**有限图推导，待复核。** 给定除一根实轴以外的全部坐标时，该轴的符号是零场 Ising 图。[匿名桥](../arrival/blind.md)把真实平方半径削弱。即使只读未被访问点的符号，削弱也可能改变这些符号的联合律。下文给出任意符号子表的双向相对熵上界，右边是未钉扎时同一对子表位置的二点损失，不依赖逐个钉扎的顺序。

## 两个耦合表

有限图上取零外场 Ising 符号，$0\le J'_{ij}\le J_{ij}$。令
$$
      G_{ij}=\langle\sigma_i\sigma_j\rangle_J,\qquad
                 G_{ij}'=\langle\sigma_i\sigma_j\rangle_{J'} .
$$
在任意点集 $S$ 上，两份符号边缘分别记为 $\mu,\nu$。则
$$
 \boxed{\qquad
      D(\mu\Vert\nu)+D(\nu\Vert\mu)
          \le\sum_{\{i,j\}\subset S}\operatorname{arctanh}(G_{ij})
                                                 (G_{ij}-G'_{ij}).
       \qquad}                                                       \tag{1}
$$
只计互异位置的无序对。若 $\sup_i\sum_j J_{ij}\le C$，可将 $\operatorname{arctanh}G_{ij}$ 换成 $(C/\tanh C)G_{ij}$，因给定其它全部符号时单点条件均值的模至多 $\tanh C$。右边还可进一步放大为相应的平方和，只用原图二点。

对 $S$ 上函数写 $\nabla_i\nabla_j F=F_{++}+F_{--}-F_{+-}-F_{-+}$，其余坐标任选。若全部混合差分非负，称 $F$ 超模。对每个这样的 $F$，
$$
                       \mu F\ge\nu F .                              \tag{2}
$$
事实上在两份零场 FK 表上耦合，使较小表的开边包含于较大表。可以用逐边热浴的同一均匀数，因边强为 $J$ 时热浴开边概率是 $1-e^{-2J}$ 或 $\tanh J$，前者用于两端已由其余边接通的情形。对每张表分别以各块独立公平号求符号均值。合并两块使均值之差等于把两块共用的符号作混合差分再除以四。逐点翻号的望远镜和把该差分写成两块之间的非负混合差分之和，故均值不减。

另一方面逐份其余符号都有
$$
        0\le\nabla_i\nabla_j\log\mu
                         \le 4\operatorname{arctanh}(G_{ij}).        \tag{3}
$$
左端是铁磁 Ising 的格条件在边缘下保留，也可由两点条件关联直接得到。右端用[两个鬼点的交比](../../embedding/association/hessian.md#两个鬼点间的作用)。具体地，把 $S\setminus\{i,j\}$ 内所有符号固定。再在 $i$ 加共同实场，使 $j$ 取正负时 $i$ 的条件均值互为相反数。该场不影响交比，两条件均值之差为
$2\tanh(\nabla_i\nabla_j\log\mu/4)$。由 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)，把其它所有钉扎及共同实场一并去掉只会增大此差。无背景时它是 $2G_{ij}$，即得 (3)。

对 $\log\nu$ 同样有左侧非负，故
$$
           \sum_{\{i,j\}\subset S}
                      \operatorname{arctanh}(G_{ij})\sigma_i\sigma_j
                      -\log\mu+\log\nu
$$
超模。用 (2) 即得 (1)。更精确地，若只在 $S$ 内读数，可将上界中的 $\operatorname{arctanh}G_{ij}$ 换成删去 $S\setminus\{i,j\}$ 后重算的二点的反双曲正切。确实删点后的固定邻点只给实场，把这些实场去掉再用同一定理即可。

## 三维普通桥给出的下界

考虑三维最近邻、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、任意固定有限 $N\ge3$、W、[纯牛顿平台](../plateau/selector.md)上的可积纪录。先对有限偶周期图取热力学极限，再沿纪录取格距极限。记 $n=R^3,\ m_R=n b_R,\ \alpha=1/\sqrt2$。用一份非负光滑紧支的磁窗 $f$，$G(f,f)=1$，此后 $G$ 专指连续核 $1/|x-y|$。单根磁腿的单位为 $\sqrt2$ 倍实际坐标除以 $n\sqrt{g_R}$。选有界开盒 $B$ 包含 $f$ 的支撑。

按[真实时间](../traceaxis/active.md#普通链的绝对时间)抽一条 $f,f$ 普通桥并按质量归一，记 $\gamma$ 为全部步列与停留时间，$T_i$ 为各点扣量。在余图抽实际自旋 $(X_i^*,Y_i)$，$X$ 一轴，$Y$ 为其余全部坐标。令
$$
       r_i=\sqrt{1-|Y_i|^2},\qquad
         r'_i=\sqrt{r_i^2-T_i}=|X_i^*|,
           \qquad J_{ij}=\beta_*r_i r_j,\quad
                        J'_{ij}=\beta_*r'_i r'_j
                  \quad(i\sim j).
$$
给定 $\gamma,Y$ 时，$X^*$ 的符号正是 $J'$ 对应的零场 Ising。若不用桥，直接给定 $Y$ 时则是 $J$。用 $C_{ij},C'_{ij}$ 表这两份符号二点，$C^D_{ij}$ 表在 $J$ 图删去 $D\setminus\{i,j\}$ 以后的二点。

给定固定 $t>0$，在 $B$ 对应的格点上各自以概率
$$
                         p=\min(1,t/(n g_R))
$$
独立选点，得 $S$，与其余变量独立。存在 $c>0$ 和 $t_0<\infty$，对所有固定 $t\ge t_0$，
$$
 \boxed{\quad
  \liminf_R\mathbb E\sum_{\{i,j\}\subset S}
                        C^S_{ij}\,(C_{ij}-C'_{ij})
                                      \ \ge\ c\sqrt t .
       \quad}                                                       \tag{4}
$$
期望按上述真实桥、余图和独立抽签的联合概率取。因为对 $C^S_{ij}$ 已排除两端是否被抽到的影响，也可将右式所约束的量写成 $p^2$ 乘 $B$ 上全部无序点对的期望和。这里不要求 $b_R/g_R$ 有正下界，也没有给出排除 (4) 的上界。

### 比较两份符号资料

令 $\mathbb P'$ 为上述实验，只保留 $(\gamma,Y,S)$ 与 $S$ 上的 $X^*$ 符号。令 $\mathbb P$ 保持 $(\gamma,Y,S)$ 的边缘，符号改在未扣量的 $J$ 图重抽。由 (1) 及其删点版本，
$$
        D(\mathbb P'\Vert\mathbb P)
          \le C\,\mathbb E\sum_{\{i,j\}\subset S}
                                  C^S_{ij}(C_{ij}-C'_{ij}).         \tag{5}
$$
以下的检验不读 $\gamma$。把它忘掉以后，$\mathbb P$ 相对真空实验的密度在二阶均方有一致界。真空实验是原图抽自旋 $(X,Y)$，保留 $Y,S$ 及抽中点的 $X$ 符号。确实相对密度只读 $Y$，是
$$
               \frac{\mathbb E[X_R(f)^2\mid Y]}
                                   {\mathbb E X_R(f)^2},
        \qquad X_R(a)=\frac{\sqrt2}{n\sqrt{g_R}}
                                    \sum_i a(i/R)X_i .
$$
这是[给定横色后开桥](depletion.md#开桥后的资料)，二阶界由磁四阶矩给出。

取 $0\le v\in C_c^\infty(B)$，在 $f$ 支撑上严格正。记
$$
       P(U;v)=\tfrac12\int v(z){:U(z)^2:}\,dz .
$$
此式先对牛顿高斯场 $U$ 使用。按[匿名总占用的读数](../arrival/blind.md#匿名总占用恰好留下一个磁平方的条件误差)，只用 $Y$ 有同一份测试 $A_R$，在真空和 $\mathbb P'$ 下分别给出极限
$$
      P(U;v),\qquad P(U;v)+L(v),\qquad
           L(v)=\lim\frac1{\alpha m_R}\sum_i v(i/R)T_i .
                                                                    \tag{6}
$$
这里 $U$ 分别为 $X$ 或 $X^*$ 的磁极限。具体地，选 $Y$ 中一根实轴 $Z$，取
$$
     \frac1{\alpha m_R}\sum_i v(i/R)(r_i^2-Z_i^2)
                      + P_\epsilon(Z_R;v) .
$$
末项为按 $G$ 定心的磁场平滑平方的一半。两律中第一项分别用[纯张量](../frequency/residual.md#等式)和[余图的平方差](../reconnect/spare.md#余图中的二次投影)，因 $r_i^2=(X_i^*)^2+T_i$。先固定 $\epsilon$ 取格距极限再送 $\epsilon\downarrow0$，或取共同对角列。收敛可带任意固定套磁窗。$L$ 有[参考桥的占用律](../saturation/zero.md#牛顿平台)，所以有固定 $a,c_0>0$ 使 $\Pr\{L(v)>3a\}>c_0$。

### 稀疏符号的白噪声

记 $\sigma_i$ 为报告的符号，对 $B$ 内的实光滑紧支窗 $h$，形成
$$
            Z_R^{\rm obs}(h)=\frac{\sqrt2}{pn\sqrt{g_R}}
                            \sum_{i\in S} h(i/R)r_i\sigma_i .
$$
在真空或 $\mathbb P'$ 下，与上节读数一起，对每份固定的有限窗表都有
$$
             Z_R^{\rm obs}\Longrightarrow U+\sqrt{2/(Nt)}\,W ,
                                                                    \tag{7}
$$
$W$ 是独立标准白噪声。

在 $\mathbb P'$ 下先用 $r'_i$ 代替 $r_i$。换回的平均绝对费用至多为常数乘实际访问点数的均值除以 $n\sqrt{g_R}$，因抽签独立，两半径之差至多为一且只在访问点非零。访问 $B$ 的格步数均值为 $O(m_R)$，由[访问次数与停留的比较](../steep/coordinate.md#真时间与条件均时)及[紧区时间矩](../saturation/zero.md#宽纪录)给出。因此费用 $O(b_R/\sqrt{g_R})=o(1)$，这里用 $b_R\lesssim g_R$。

改完以后，两种实验中都是从相应真实自旋独立抽签。给定自旋及所有旧资料，抽签带来的均值就是相应真实磁窗。单项的模至多为 $C_h\sqrt{g_R}/t$，条件方差为
$$
         \frac{2(1-p)}{tn}\sum_i h(i/R)^2 X_i^2
$$
或将 $X_i$ 换成 $X_i^*$。这依概率趋于 $2\int h^2/(Nt)$，因有限窗的平方差按 $m_R$ 定标紧，半径扣量也是此阶，而 $m_R=o(n)$。故直接将条件特征函数逐项展开至二阶即得 (7)，极限噪声与全部原读数独立。这里只检验报告本身，不使用稀疏条件预测的额外定理。

### 定心平方的指数误差

取紧支光滑非负对称单位积分核 $\eta$，记 $K_l=\eta_l*$，$\tau=2/(Nt)$，$l=t^{-1/2}$，取 $t_0$ 使平滑均留在 $B$ 内。令
$$
       B_t=\tfrac12\int v(z)\left[
          (K_l(U+\sqrt\tau W))(z)^2
          -\mathbb E (K_l(U+\sqrt\tau W))(z)^2\right]dz .
$$
对固定 $a>0$ 有
$$
        \Pr\{|P(U;v)-B_t|>a\}\le C_a\exp(-c_a\sqrt t).
                                                                    \tag{8}
$$
具体把 $U$ 表为 $G^{1/2}$ 作用在另一独立白噪声上。差为中心二次型的一半，写 $V$ 为乘 $v$，其对称算子有以下三个块，另一交叉块为转置，
$$
 \begin{aligned}
   D_{11}&=G^{1/2}(V-K_l V K_l)G^{1/2},\\
   D_{12}&=-\sqrt\tau\,G^{1/2}K_l V K_l,\qquad
   D_{22}=-\tau K_l V K_l .
 \end{aligned}
$$
有 $\|D\|_{\rm op}\le C l,\ \|D\|_{\rm HS}^2\le C l$。为证算子范数，用
$\|(1-K_l)G^{1/2}\|_{\rm op}\le C l$，由 Fourier 乘子直接得到；$V G^{1/2}$ 在二阶空间有界，因为 $V G V$ 由局部可积性有界。将 $V-K_l V K_l$ 写成 $(1-K_l)V+K_l V(1-K_l)$，交叉块用 $G^{1/2}K_l V=K_l G^{1/2}V$ 即可。

对 Hilbert–Schmidt 范数，第一块的平方为对 $v(x)v(y)$ 积分，核为
$$
      G(x-y)^2-2(K_l G)(x-y)^2+(K_l K_l G)(x-y)^2 .
$$
这可先对两端都平滑再取极限。若 $\eta$ 选为径向，在距离超过两份平滑支撑时由调和性三项直接消去。近处 $G^2$ 在 $O(l)$ 球内积分为 $O(l)$，两枚平滑核均为 $O(1/l)$，同样够用。第二块范数平方至多为
$\tau\|G^{1/2}K_l V\|_{\rm HS}^2=\tau(K_l K_l G)(0)\int v^2=O(\tau/l)$。
末块至多为 $\tau^2\|\eta_l\|_2^2\int v^2=O(\tau^2/l^3)$。三项均为 $O(l)$。沿特征值展开中心高斯平方，参数 $\lambda$ 满足 $|\lambda|\|D\|_{\rm op}\le1/2$ 时对数矩母函数至多 $C\lambda^2\|D\|_{\rm HS}^2$，取 $\lambda=\pm c_a/l$ 即得 (8)。

### 回到相对熵

固定 $t$，将 $B_t$ 以有限个中心的 Riemann 和在二阶均方逼近到充分小，再用 (7) 中同一组报告测试，定心常数仍取极限的常数。用 $A_R$ 减去这份测试，考察差大于 $2a$ 的事件。由 (6)–(8)，对充分大 $t$，$\mathbb P'$ 下概率的下极限至少为 $c_0/2$。真空概率上极限至多为 $C_a e^{-c_a\sqrt t}$，取有限近似时可以让误差超过 $a/4$ 的概率小于同一指数。用开事件的下极限和闭事件的上极限即可。

由 $\mathbb P$ 在这份资料上相对真空的二阶密度界，$\mathbb P$ 下上极限仍至多为 $C e^{-c\sqrt t}$。缩至这个二值事件，得
$\liminf_R D(\mathbb P'\Vert\mathbb P)\ge c'\sqrt t$。代入 (5) 即为 (4)。这里 $\sqrt t$ 来自观测到的场在尺度 $t^{-1/2}$ 上与白噪声同阶，整份检验未使用格点的条件符号预测等于高斯预测。
