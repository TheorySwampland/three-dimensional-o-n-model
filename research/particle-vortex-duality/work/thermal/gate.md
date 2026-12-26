# 一次正场横向隙检验自由柱最低荷能量

**条件定理，研究推导待复核。** 取[可见方柱](visible.md)的一条柱极限，横宽 $K>0$ 固定，物理格距 $1/R$，逆温 $b_R$，磁密度 $e^{\mathrm i\theta}/v_R$。仍假设临界标准柱曲率一致有界、$X_{b_R}(R)\le C R^3v_R^2$ 及全格极限分离磁二点非零。横截面格点集记为 $\Lambda_R$。取正整数 $q$ 固定，沿同一序列记
$$
       a_{q,R}=R E_q^{\rm fr}(\Lambda_R)\longrightarrow a_q,
                       \qquad e_q=e_q(K)\ge a_q .
$$
$E_q^{\rm fr}$ 表格步能量，$e_q$ 表格距极限中普通同号磁窗能见的最低能量。真能量收敛可用再选列。

对每个固定 $H>0$，在**同一自由柱**全体站点加场 $h\cos\theta$，$h=H/(R^3v_R)$。记 $d_R(H)$ 为该场下的物理横向质量，亦即
$$
      d_R(H)=-R\lim_{n\to\infty}\frac1n\log
             \sum_{x,y\in\Lambda_R}
                    \langle\sin\theta_{0,x}\sin\theta_{n,y}\rangle_h .
$$
则
$$
        \boxed{\qquad
         \sup_{H>0}\limsup_R d_R(H)>a_q
                                \quad\Longrightarrow\quad e_q=a_q .
              \qquad}                                               \tag{1}
$$
甚至若 $e_q>a_q$，每一固定 $H$ 都有 $\limsup_R d_R(H)\le a_q$。这里先在原格取无限时间率。这个条件不问整壳角表可否从磁窗预测，也不用零场真能量的孤立性。

特别地，若在一列 $K\to\infty$ 的同列自由柱上，各自的 $\sup_{H>0}\limsup_R d_R(H)$ 无穷，则[宽板公式](planar.md)中 $I_{\rm mag}=I$，并有 $M=\mu$。对单个密度 $b$，只需沿 $q/K^2\to b$ 有 (1) 的严格不等式。这里的横向质量下界仍是一项输入，不能用固定格距时 $h\to\infty$ 的强场事实代替。

## 横向二点确实控制整个反号奇谱

设 $P_h$ 为[角转移](../../../ising-to-o-n/work/lee/spectrum.md#传递算子)在每端再添半层磁场后除以其首值 $\lambda_h$，单位正首向量为 $\psi_h$。$P_h$ 是正自伴收缩，与 $\theta\mapsto-\theta$ 对易。则
$$
        \big\|P_h^n\big|_{\rm odd}\big\|=\exp(-n d_R(H)/R).
                                                                    \tag{2}
$$
证明只在固定格距。给定 $X=\cos\theta$ 后，$Y=\sin\theta=\sigma\sqrt{1-X^2}$，符号是零场铁磁 Ising。两个时间层上任意有界的反号奇函数，按各层符号作有限 Fourier 展开，系数可依赖该层 $X$。条件 Ising 相关的绝对值逐项由两层之间的符号二点和控制，允许常数依赖层大小和函数界。事实上按正边高温展开作路径配对，奇数腿至少一对跨层，亦可用零场 Ising 配对上界。更直接用 FK 赋色，若无跨层簇，每侧奇数个符号的乘积不可能全部按簇偶配。

同一对点的符号二点在积分后至多为横向二点的常数倍。固定其余振幅与这些点的横坐标分量的符号，两个绝对振幅在给定余量下的密度相对两份独立 Haar 振幅边缘有上下正界。因为只改变所涉邻边及两份场，求和全部符号仍保留此界。条件符号二点非负，且对这两个绝对振幅分别不减。相对乘积律限制两振幅都至少 $1/2$ 只损失固定比例，故可补上两份振幅。先在有限自由柱作此比较，再取长柱极限。

由此，任一有界奇函数的两层配对的指数率至少为所述横向质量。各横向二点非负，整层和已有正谱表示，其率存在。用稠密性和谱投影即得 (2)，反向只用整层正弦本身。有限柱的角函数无需任何格距一致的符号展开系数。

## 实场传递的端向量重叠

零场写作 $P=P_0,\ \psi=\psi_0$。对任一固定 $H,K$ 有
$$
          \log(\lambda_{2h}/\lambda_0)\le C_{H,K}/R,
                     \qquad
             \langle\psi,\psi_h\rangle\ge c_{H,K}>0.                \tag{3}
$$
第一式用[局部磁压强 (4)](../insertion/pressure.md#一个半径的磁压强)，给自由长柱加场的单位时间对数配分增量至多 $C_H|\Lambda_R|/R^3$，再取时间率。薄端层的取法不影响率。

取 $l=\lceil D_K R\rceil$，$D_K$ 为横宽的充分大固定倍数。沿长 $l$ 的转移以实角正积分和 Cauchy，磁场两端各计半层，得到
$$
          \lambda_h^{2l}
         \le \lambda_0^l\langle\psi_h,P^l\psi_h\rangle
                                  \lambda_{2h}^l .
$$
因为 $\lambda_h\ge\lambda_0$，故 $\langle\psi_h,P^l\psi_h\rangle\ge c_{H,K}$。在[自由柱两端接网络 (4)](../insertion/pipe.md#在一段直柱两端加铁磁网络)取 $D_1=\psi_h\otimes\psi_h$，得
$$
               \langle\psi_h,P^l\psi_h\rangle
                         \le C_K\langle\psi,\psi_h\rangle^2 .
$$
确实 $\psi_h/v$ 对零场自由端半权 $v$ 取商后 Fourier 系数非负，由带场半柱增长至无穷即见。也可直接对有限延长的正端向量作比较再取极限。上述两端比较的步长只需横宽的充分大倍数，由[任意形状的删边比较](visible.md#转移核的三个界)可取所述 $l$。这证明 (3)。特别是
$$
                       \langle\psi,P_h^n\psi\rangle\ge c_{H,K}^2
                             \qquad(n\ge1).
$$

## 两个平面片与一个中间板

在单层定义
$$
  W^\alpha=\frac{\exp(b_R\sum_{x\in\Lambda_R}\cos(\theta_x-\alpha))}
           {\langle\psi,\exp(b_R\sum_x\cos\theta_x)\psi\rangle},
          \qquad V_j=\int e^{\mathrm i j\alpha}W^\alpha
                                               \frac{d\alpha}{2\pi}.
$$
$V_{-j}=\bar V_j$，$\langle\psi,V_0\psi\rangle=1$。这是[有限强度的平面片](plate.md)，本页分母用本柱真空。同页 (1) 的证明由[两片正场混合压强](../shell/wire.md#仅两片有场时的比较)直接适用，特别是
$$
                        \|P^{\lceil R\rceil} V_j\psi\|\le C_K .
                                                                    \tag{4}
$$
只用一张片和其时间镜像，故也可由归一二片的混合压强直接对两个片角积分后得到。

给两个这样的平面片各加一个自由方向 $\alpha,\beta$。两片间相隔 $2m+n$ 步，中间的 $n$ 步加真实场 $h$，首末各半层，另两边各有 $m$ 步空白。记
$$
     u_j=P^m V_j\psi,\qquad
     D=\langle u_0,P_h^n u_0\rangle,\quad B=\langle u_0,P_h^n u_q\rangle,
     \quad A=\langle u_q,P_h^n u_q\rangle,\quad
                 A'=\langle u_{-q},P_h^n u_q\rangle .
$$
所有量实且非负，因相应磁角色 Fourier 系数非负。两个方向积分后，$A/D,A'/D,B/D$ 分别为两方向的异号、同号、单边 $q$ 角色均值。下文内积对第一槽共轭。实场使中间配分乘上的标量归一在三个比值中均消去。对 $m\ge 2\lceil R\rceil$ 有
$$
 \begin{split}
   A &\ge D\, \exp[-a_{q,R}(2m+n+2)/R],\\
   A' &\le B^2/D,\\
   A-A'&=2\langle \operatorname{Im}u_q,P_h^n\operatorname{Im}u_q\rangle
               \le C_K \exp[-2a_{q,R}(m-\lceil R\rceil)/R
                                              -n d_R(H)/R].
 \end{split}                                                        \tag{5}
$$
第一式是单一总角色的 Ginibre 单调，撤去中间场并删去外部，再按[两端接线下界](../../../ising-to-o-n/work/large-charge/bracket.md#下界与中心常数)处理带两层额外端点的柱。第二式来自同号的**负**比较。具体对两个方向自旋的正源逐次求导。已求过任意次非负方向偏导的配分多项式仍稳定，故[正源混合对数导数非正](../../../ising-to-o-n/work/large-charge/dispersion.md#三种协方差)仍成立。将
$\partial_\alpha^i\partial_\beta^j$ 的系数写为 $b_{ij}$，这里下标表示给 $e^{\mathrm i\alpha}$ 和 $e^{\mathrm i\beta}$ 的源求导，得到 $b_{i+1,j+1} b_{ij}\le b_{i+1,j} b_{i,j+1}$。在非负源处先取严格正值，逐次相乘后再令试验源为零，得 $b_{qq}b_{00}\le b_{q0} b_{0q}$。这正是第二式。末式用 (2)、(4) 及零场在荷 $q$ 上的真谱底，$\operatorname{Im}u_q$ 为反号奇函数。

固定 $H$，$m/R\to T$ 后，$u_0$ 与 $\psi$ 之差范数至多 $C_K e^{-\gamma_K T}$ 的上极限，其中 $\gamma_K>0$ 来自[真空隙](visible.md#转移核的三个界)。于是由 (3)，$T$ 充分大时有 $D\ge c_{H,K}'$，且对此所需的 $T$ 与 $n$ 无关。

## 若真实谱底对磁窗不可见

设 $e_q>a_q$，取 $n=\lfloor lR\rfloor,\ m=\lfloor TR\rfloor$，先固定 $l>0$。断言
$$
                      \lim_{T\to\infty}\limsup_R
                                  e^{a_{q,R}T} B=0 .                \tag{6}
$$
换 $u_0$ 为 $\psi$ 后，由 (4) 与真空隙，该标度下误差至多 $C_K e^{-\gamma_K T}$。在 $P^m$ 上把物理宽度约一的留白给 $V_q\psi$，另外一段物理宽度约一的留白给 $P_h^n\psi$。故左端上极限由
$$
              C_K \,\big\|\mathbf1_{\text{荷 }q}
                     P^{m-\lceil R\rceil}P_h^n\psi\big\|
$$
乘 $e^{a_{q,R}T}$ 上盖。经留白的 $P_h^n\psi$ 除了标量 $(\lambda_0/\lambda_h)^n\le1$ 外，正是一段真实磁指数制备的向量。对其在固定宽度留白后的反射范数，可用有限个普通磁多项式向量，以任意精度一致逼近。说明这一点。范数平方使用两个互离的反射板，每板总磁表为 $H$ 乘整块指标。逐层端点半权及边缘指标可用柱内光滑紧支表近似，误差的磁二阶矩由 $X_{b_R}(C_{K,l}R)\le C'_{K,l}R^3v_R^2$ 和误差支撑的相对体积控制。复 Wick 使指数 Taylor 尾在二范数中一致小。取荷 $q$ 分量为收缩，有限多项式可以只取该总荷。这里 $H,K,l$ 均固定。

误差在剩余传播段上至少按 $a_{q,R}$ 衰减，乘上 (6) 的因子后仍为任意小。对有限近似，先在固定 $T$ 下取格距极限。每个普通磁多项式的荷 $q$ 反射向量至少按 $e_q$ 衰减，见[宽板公式的末节](planar.md#低密度缩放和取等判别)的多余腿抽配证明。故乘上 $e^{a_q T}$ 后，$T\to\infty$ 仍趋零。这就证明 (6)。

若某一固定 $H$ 有 $\limsup_R d_R(H)>a_q$，选列使 $d_R(H)\ge a_q+\eta$，$\eta>0$。把 (5) 联合，乘 $e^{2a_{q,R} T}$，先送格距、再送 $T\to\infty$。由 $D$ 的下界及 (6)，
$$
                   c'_{H,K}e^{-a_q l}
                            \le C_{K,q}e^{-(a_q+\eta) l}.
$$
最后才令 $l\to\infty$ 即矛盾，证毕。中间板在任一固定 $l$ 时才用普通磁多项式逼近，绝不要求逼近成本对长板一致。

将 $q=1$ 代入可见，若 $e_1(K)>a_1$，则**每个固定的物理正场**都满足 $d_R(H)\to a_1$。下界由横向二点随正场增加不增、零场一荷首态有正 Fourier 重叠给出。若一列 $K\to\infty$ 上各有 $e_1(K)=a_1$，由[有限宽度一荷估计](strip.md)及 (2) 中的 $M$ 下界即得 $M=\mu$。
