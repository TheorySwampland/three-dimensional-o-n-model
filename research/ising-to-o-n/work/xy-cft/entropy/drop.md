# 一格平移的单侧 Fisher 损失定量控制整份预测

三维临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界。$X$ 是位于负侧、距零层与直径均为固定比例 $R$ 的盒内全部真角，$Z_j$ 为第 $j$ 张整格层，按同一组横向坐标编号。将 $X$ 经任意私有通道降为 $U$。不要求有标度极限。记
$$
     P_i=P_{X,Z_i},\qquad \bar P_i=P_{U,Z_i},\qquad
     J=R^2\big(H^2(P_0,P_1)-H^2(\bar P_0,\bar P_1)\big)\ge0 .
$$
这里 $H^2$ 是平方根差的积分平方范数。再记
$$
     a=E\,\big\|P(X\in\cdot\mid U,Z_0)
                         -P(X\in\cdot\mid U)\big\|_1 ,
$$
其中范数取总变差质量。对 $0<\beta\le1$ 如[低似然命中界](avoid.md)，有
$$
 \boxed{\qquad
        J\le C a^{1/3},\qquad
        a\le C\exp\!\left[-c\min(R,\log^+(1/J))^\beta\right].
           \qquad}                                                   \tag{1}
$$
$J=0$ 时对数按正无穷取值。因而在 $R\to\infty$ 时，**只用一处、一次实际整层平移的 Fisher 损失**即可判定整份真角预测是否能压到本盒给定的粗表。这里没有另掺一份独立边缘积。与[一对镜像盒的两种 Fisher 比较](../channel/one.md#掺入一份边缘乘积)的区别是对面保留了一整张真层。

## 后验与一步转移

以 $\nu,\mu,\pi$ 分别为 $X,U,Z_0$ 各自边缘，$\nu_u$ 为给定 $U=u$ 时 $X$ 的律。写
$$
    K_i(x,z)=\frac{dP_i}{d(\nu\otimes\pi)},\qquad
    k_i(u,z)=\int K_i(x,z)d\nu_u(x),\qquad
    \rho_i(x,u,z)=K_i(x,z)/k_i(u,z).
$$
所有核严格正，原盒有限能量已足够。记 $K=K_0,k=k_0,\rho=\rho_0$，$dq=d\mu\,d\pi$，$dq_*=d\nu_u\,dq$。则 $a=\int |K-k|dq_*$。一步正 Markov 转移 $T$ 只作用在整层坐标，故
$$
               K_1=TK,\qquad k_1=Tk,\qquad
                 k_1\rho_1=T(k\rho).
$$
对每个 $u,z$，$\rho_i\,d\nu_u$ 即为相应的后验。展开两个 Hellinger 距离得
$$
         J=R^2\int\sqrt{k k_1}
                   \int|\sqrt{\rho_1}-\sqrt\rho|^2d\nu_u\,dq .      \tag{2}
$$
即使 $U$ 用了随机数，先将两份真联合律加上给定 $X$ 后的同一通道并保留 $X$，原距离不变，故 (2) 保持。

## 后验开方的带权一步能量

取[单侧删边的平方矩](rank.md#真实半空间上的有限维近似)的自由内盒边缘 $\nu'$，使
$$
       K(x,z)\le C\frac{d\nu'}{d\nu}(x) v(z),
                    \qquad \int v^2 d\pi\le C .
$$
令 $w(u)=\int (d\nu'/d\nu)d\nu_u$，则 $\int w\,d\mu=1$，$k\le C w v$，$k_1\le C w T v$。在 $G=\{w\le M\}$ 上
$$
       \int_G(k^3+k_1^3)\,dq\le C M^2 .                            \tag{3}
$$
确实先取出两次上界，再用每个 $z$ 上对 $\mu$ 的行积分为一。这一步不要求 $v$ 有三阶矩。

取 $b\ge1$，令 $\phi_b(t)$ 为 $\log t$ 截到 $[-b,b]$，$\psi_b(t)=\exp(\phi_b(t)/2)$。对正数 $t,s$，
$$
             (t-s)(\phi_b(t)-\phi_b(s))
                      \ge4|\psi_b(t)-\psi_b(s)|^2.
$$
可先将 $t,s$ 也截到 $[e^{-b},e^b]$，再作积分 Cauchy。令 $g(u,z)$ 为向量 $\mathbf1_G(u)\psi_b(\rho(\cdot,u,z))$，每个 $u$ 的范数取在 $L^2(\nu_u)$，其平方至多为 $1+e^{-b}$。对 $\pi(dz)T(z,dz')$ 的对称律，用 $k'=k(u,z')$ 和 $g'=g(u,z')$，得
$$
 \begin{aligned}
    R E_{q,T} [k k'\|g-g'\|_2^2]
        &\le \tfrac R2\int_G k k_1
                 \int(\rho-\rho_1)\phi_b(\rho)d\nu_u\,dq\\
        &\le C b M\sqrt J .                                         \tag{4}
 \end{aligned}
$$
第一行是交换两格层后用 $T(k\rho)=k_1\rho_1$。第二行先在内端由 $\|\rho-\rho_1\|_1\le2\|\sqrt\rho-\sqrt{\rho_1}\|_2$，再用 (2) 与 $\int_G(k k_1)^{3/2}dq\le C M^2$。这是对整份后验的平方距离，因而没有给每个原格字母分别付一次能量。

## 从权重回到真实整层

在[删去低值转移 (4)](avoid.md#一次删去低值转移)中，标量可换成上述范数一致有界的向量。确实对固定 $u$，可逆链的 $l$ 步能量比较逐坐标相加，命中时直接用向量范数。于是对 $l\le BR$，$B\ge1$，在 $U$ 与整层链独立时，
$$
       E\|g(U,Z_l)-g(U,Z_0)\|_2^2
          \le C B\{e^{2t}b M\sqrt J+e^{-c\min(t,R)^\beta}\}.
                                                                    \tag{5}
$$
可在相同独立律下将 $g$ 换回 $\sqrt\rho$。每端增加的均方误差至多
$$
                C\{M^{-1}+e^{-c b^\beta}\}.                        \tag{6}
$$
因为 $\int\rho\,d\nu_u=1$，舍去 $G^c$ 只付 $\mu(G^c)\le M^{-1}$。下截断只付 $e^{-b}$。上截断时先舍去 $k<e^{-b/4}$，由[完整半空间负尾](half.md)得所需界。其余部分有
$$
      \int_{\{\rho>e^b,\,k\ge e^{-b/4}\}}\rho\,dq_*
             \le e^{b/4}\int_{\{K>e^{3b/4}\}} K\,dq_*
             \le C e^{-b/8},
$$
由[真实密度的 $3/2$ 阶矩](nearly.md)即可。若用该页常数可直接固定指数 $3/2$。

置 $S=\min(R,\log^+(1/J))$，先设 $S$ 足够大，取 $t=b=S/16$，$M=e^t$。则 (5)–(6) 给出
$$
    E\|\rho(\cdot,U,Z_l)-\rho(\cdot,U,Z_0)\|_1^2
                       \le C B e^{-c S^\beta} .
$$
乘上 $k(U,Z_l)$ 后取一次平均，利用 $k$ 的 $3/2$ 阶矩及两概率之差的范数至多二，有
$$
        \int |T^l K-\rho\,T^l k|\,dq_*
                       \le C(B e^{-c S^\beta})^{1/3}.              \tag{7}
$$
确实左侧是先给定 $U,Z_0$ 后，在 $Z_l$ 处取带权差再作条件 Jensen。

取 $l=\lfloor BR\rfloor$，由[远半空间混合](decay.md#整个小盒)有 $\int |T^lK-1|dq_*\le C B^{-d}$，$d>1/2$，$T^lk$ 也有同样的界。且 $\rho$ 对 $\nu_u$ 的积分为一。由 (7) 及三角不等式，
$$
           \int |\rho-1|dq_*
                     \le C B^{-d}+C(B e^{-c S^\beta})^{1/3}.
$$
取 $B=\exp(c' S^\beta)$，$c'$ 足够小，再由 $k$ 的 $3/2$ 阶矩把 $q$ 换成 $kq$，得到 (1) 的第二式。$S$ 有界用平凡界。

## 压缩使一步损失小

写 $d_X=R(K_1-K)$，$d_U=R(k_1-k)$。对所有 $j\ge0$，$K_j-k_j=T^j(K-k)$，故一阶范数至多为 $a$。用[二阶格差的总变差界](../channel/measure.md#联合概率律)，在前方 $\lceil R\sqrt a\rceil$ 步上平均一次差分，即得
$$
                      \int|d_X-d_U|dq_*\le C\sqrt a .
$$
实际取 $l=\max(1,\lceil R\sqrt a\rceil)$，两端值之差付 $2Ra/l$，与首步差的偏差付 $C(l-1)/R$。若 $l$ 较大，始终可在固定较大正隙区间使用同一二阶格差界。

以 $D=K+K_1+k+k_1$ 为密度，写 $b_X=d_X/D,b_U=d_U/D$。则二者在 $Dq_*$ 下有一致四阶矩，因
$$
               \int |b_X|^4D\,dq_*
                \le \int (K+K_1) R^4|\log(K_1/K)|^4\,dq_*\le C ,
$$
最后用了[全部位移矩](score.md)。同理适用于 $b_U$。于是插值得 $\|b_X-b_U\|_{L^2(Dq_*)}\le C a^{1/6}$。置
$$
   e_X=\frac{R(\sqrt{K_1}-\sqrt K)}{\sqrt D},\qquad
   s_X=\frac{\sqrt{K_1}+\sqrt K}{\sqrt D},
$$
$e_U,s_U$ 同理。$e_X,e_U$ 也有一致四阶矩，用同一对数界即可。$e_Xs_X=b_X$，$e_Us_U=b_U$，而 $\max(s_X,s_U)\ge1/\sqrt2$。因此
$$
 |e_X-e_U|\le\sqrt2\{|b_X-b_U|+(|e_X|+|e_U|)|s_X-s_U|\}.
$$
在 $Dq_*$ 下 $\|s_X-s_U\|_2^2\le C a$，故其四阶范数至多 $C a^{1/4}$。从而 $\|e_X-e_U\|_2\le C a^{1/6}$。最后可用更精确的一步估计，在恒等式
$$
             J=\int (e_X-e_U)(e_X+e_U)D\,dq_*
$$
中直接以 $4/3$ 阶控制 $b_X-b_U$，由一阶与四阶插值得 $C a^{1/3}$，另项用 $s_X-s_U$ 的二阶范数。即得 (1) 第一式。

## 磁窗的单侧判据

再假设[非零全格距磁极限](../normalization.md)。$X$ 取参考立方体的真记录，$U_h$ 为本盒递增加细的固定磁窗分箱。则[真盒检验 (P)](grid.md)等价于
$$
             \lim_{h\to\infty}\limsup_{R\to\infty} J(U_h)=0 .       \tag{8}
$$
确实 $a\to0$ 直接控制所有有界输入的真面残余预测，反向由[单侧有限秩提升 (3)](rank.md#由一致有界测试到对角)，其混合范数控制 $a$。再用 (1) 即得。这里未证明 (8) 的消失。

## 任意局部报告的对角损失

写
$$
          D_*=\int\|K(x,\cdot)\|_{L^2(\pi)}d\nu(x)
                    -\int\|k(u,\cdot)\|_{L^2(\pi)}d\mu(u)\ge0 .
$$
同样有双向估计
$$
                       a\le C\sqrt{D_*},\qquad D_*\le C a^{1/4}.     \tag{9}
$$
第一式是[格内方向逼近 (2)](compact.md#在输入立方体自身作条件平均)。具体将每个 $K(x,\cdot)$ 换成同长度的 $k(u,\cdot)$ 方向向量，平方误差除以该长度再积分恰为 $2D_*$。Cauchy 用长度积分有界，改回长度时用两个原函数在 $\pi$ 下均值为一，故平均一阶差至多再付一倍。随机通道时同样按 $\nu_u$ 析取。第二式由本页 (3) 前的删边上盖，令 $w_X=d\nu'/d\nu$，则
$$
 \begin{aligned}
    D_*&\le\iint\|K(x,\cdot)-k(u,\cdot)\|_2\,d\nu_u(x)d\mu(u)\\
       &\le C\left(\iint(w_X+w)\,d\nu_u d\mu\right)^{1/2}
              \left(\int v|K-k|\,dq_*\right)^{1/2}.
 \end{aligned}
$$
对于每个 $z$，$|K-k|$ 对 $d\nu_u d\mu$ 的积分不超过二，均值为 $a$。用 $\int v^2 d\pi\le C$ 即得。特别地，(8) 中也可把 $U_h$ 换成本盒精度增大的纯磁高斯报告。因为此时 $D_*=Q_a-R_a(t)$ 是[同场观测的精度尾](shared.md)的一半，(1)、(9) 直接给这一检验与 (L) 等价。
