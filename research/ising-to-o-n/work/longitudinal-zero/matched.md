# 按有向迹的未配端给出非负角速度

在有限铁磁图的受场平面上，下面构造一个实际角空间的散度解。它在每点非负，一阶代价受该点磁化控制。相对于[单次反射](../continuity/mirror.md)，这里可在每点只用无穷小角导数，并显式写出该导数所受的自旋加权。加权来自一条开迹上的半径削弱与角度 Poisson 平均。二阶代价则等价于这份加权密度的二阶矩。末节给出后一代价在强键路径上发散的例子。

## 未配端

有限图上另加一点 $0$，取 $\theta_0=0$，普通点自旋 $x_i=e^{\mathrm i\theta_i}$。记 $d\theta$ 为乘积角概率，令
$$
 \rho(\theta)=\exp\sum_{\{i,j\}}K_{ij}\cos(\theta_i-\theta_j),\qquad
 b_{ij}=K_{ij}/2,\qquad K_{ij}\ge0 .
$$
令 $\mathcal Z=\int\rho\,d\theta$，$\mu=\mathcal Z^{-1}\rho\,d\theta$，
$D_i=\sum_j K_{ij}$，$m_i=\mu(\cos\theta_i)$。含 $0$ 的边是同向实场。普通点的角导数记为 $\partial_i$。

对每条有向边 $u\to v$ 取非负重数 $n_{uv}$，置
$$
 A(n)=\prod_{u\to v}\frac{b_{uv}^{n_{uv}}}{n_{uv}!},
 \qquad
 a_i=\sum_j n_{ji},\quad c_i=\sum_j n_{ij},\quad
 d_i=a_i-c_i,\quad q_i=\max(a_i,c_i),\qquad
 x^d=\prod_{i\ne0}x_i^{d_i}.
$$
于是 $\rho=\sum_n A(n)x^d$。给各边副本编号。每个普通点将较少的一侧均匀单射到较多的一侧，数目相等时取均匀双射，各点独立。每对都是一入一出。点 $0$ 上一概不配。这样分成若干定向圈与有向迹。

若 $d_i\ne0$，取 $i$ 的 $|d_i|$ 个未配端中，所在迹的另一端在 $0$ 的比例，再对配对取期望，记作 $p_i(n)$。若 $d_i=0$ 则置 $p_i(n)=0$。定义
$$
             R_i=\sum_n A(n)x^d p_i(n).
$$
同时反向全部箭头，故 $R_i$ 实值。级数及任意阶导数绝对一致收敛。逐条迹计算，两个未配端都在普通点时对总净荷的贡献为零，故
$$
    \sum_{i\ne0}d_i p_i(n)=\sum_{i\ne0}d_i .
$$
特别有
$$
 \boxed{\qquad
     \int R_i\,d\theta_i=0,\qquad
     \sum_{i\ne0}\partial_i R_i
       =\sum_{i\ne0}\partial_i\rho
       =-\rho\sum_{i\ne0}K_{i0}\sin\theta_i .
          \qquad}                                                    \tag{1}
$$
对任意只读其余角的实函数 $C_i$，取 $v_i=(R_i+C_i)/\rho$，就有
$$
 \mu\bigg[\sum_i K_{i0}\sin\theta_i\,\varphi\bigg]
           =\mu\sum_i v_i\partial_i\varphi
$$
对光滑 $\varphi$ 成立。以下所有未标范围的点和只计普通点。

## 删去一条迹

令 $\pi$ 遍历从 $0$ 到 $i$，中途不再经过 $0$ 的全部有限游走，允许重复经过 $i$。普通点 $j$ 在 $\pi$ 中出现 $k_j$ 次，包括终点，记 $b_\pi$ 为边权 $b$ 的沿路乘积。令 $(a)_k=a(a+1)\cdots(a+k-1)$，定义
$$
  \Phi_i(\theta)=\sum_{\pi:0\to i} b_\pi
            \sum_n A(n)x^d\prod_j\frac1{(q_j+1)_{k_j}} .
$$
对 $\theta_i$ 的 Fourier 级数，$P_i^+,P_i^-$ 分别保留非负、非正频率，二者都保留常数。则
$$
          \boxed{\qquad R_i=x_i P_i^+\Phi_i+x_i^{-1}P_i^-\Phi_i .\qquad}     \tag{2}
$$

**证明。** 先取一条从 $0$ 到 $i$ 的指定有编号迹，终点为未配的入端。设删前重数为 $n'$，删后为 $n$。在 $j\ne0,i$ 指定了 $k_j$ 个配对，因而发生概率是
$$
    \frac{(q'_j-k_j)!}{q'_j!}=\frac1{(q_j+1)_{k_j}} .
$$
在 $i$ 要求 $d'_i>0$，等价于 $d_i\ge0$。先指定 $k_i-1$ 个配对，再要求最后一枚入端未配，条件概率是 $d'_i/(a'_i-k_i+1)$。计比例时除以 $d'_i$，和已指定的配对概率相乘恰好仍为 $1/(q_i+1)_{k_i}$。求和时，每个方向上的副本编号选择数抵消相应阶乘比，故剩 $b_\pi A(n)$。相位多一枚 $x_i$。从 $i$ 到 $0$ 的反向情形给出 (2) 的第二项。各级数的绝对收敛也可由每点分母至少为 $k_j!$ 得到。

## 正密度和实际速度

对每条 $\pi$ 与 $k_j\ge1$ 的点引入 $0\le t_j\le1$。取 $r_j=\sqrt{t_j}$，未访问的点及 $0$ 取 $r_j=1$。以 $P_r$ 表示圆周 Poisson 概率核，Fourier 乘子为 $r^{|d|}$，$P_1$ 是零角点质量。记 $\rho_r$ 为以 $r_j r_k K_{jk}$ 作耦合得到的密度。则
$$
 \boxed{\qquad
 \Phi_i(\theta)=
    \sum_{\pi:0\to i} b_\pi
      \int\bigg(\prod_{j:k_j>0}\frac{(1-t_j)^{k_j-1}\,dt_j}{(k_j-1)!}\bigg)
           \int \rho_r(\theta+\alpha)\prod_{j}dP_{r_j}(\alpha_j)
       \ \ge0 .
       \qquad}                                                     \tag{3}
$$
确实
$$
 \frac1{(q+1)_k}=\int_0^1t^q\frac{(1-t)^{k-1}}{(k-1)!}\,dt,\qquad
    t^{\max(a,c)}=(\sqrt t)^{a+c}(\sqrt t)^{|a-c|}.
$$
第一因子正是削弱入射边，第二因子正是卷积。由 (1) 取 $\varphi=\sin\theta_i$，再用 (2) 取一次频率，即得
$$
      \int\Phi_i\,d\theta
       =\int R_i\cos\theta_i\,d\theta
       =\int\rho\cos\theta_i\,d\theta=\mathcal Z m_i .              \tag{4}
$$
于是 (3) 归一后确实是磁化的一条开路展开。

记 $H_i=\int\Phi_i\,d\theta_i,\ \rho_{-i}=\int\rho\,d\theta_i$，只读其余点。置 $C(D)=2e^D$。有逐点界
$$
            |R_i|\le C(D_i)H_i,\qquad
         e^{-2D_i}\rho_{-i}\le\rho\le e^{2D_i}\rho_{-i} .
$$
第一式是因为 (3) 中给定其余全部变量时，关于 $\theta_i$ 的因子是 $e^{u\cos(\theta_i-\eta)}$，$0\le u\le D_i$。其 Fourier 系数绝对和为 $e^u$，常数项至少为一。用 (2) 再付二倍即可。第二式直接比较密度的最大最小值。

因此取
$$
              v_i=\frac{R_i+C(D_i)H_i}{\rho}
$$
即给出非负光滑速度，并且
$$
  \boxed{\quad
        \mu v_i=C(D_i)m_i,\qquad
        \mu\bigg[\sum_i K_{i0}\sin\theta_i\,\varphi\bigg]
                    =\mu\sum_i v_i\partial_i\varphi .
           \quad}                                                   \tag{5}
$$
这里无需在不同点选择一致的入射强度上界。若只关心中段，可只在中段使用一致的常数。

## 二阶代价

上述 $v_i$ 满足
$$
 e^{-2D_i}\,\frac1{\mathcal Z}\int\frac{H_i^2}{\rho_{-i}}\,d\theta_{-i}
     \ \le\ \mu v_i^2\
     \le 4C(D_i)^2 e^{2D_i}\,
                   \frac1{\mathcal Z}\int\frac{H_i^2}{\rho_{-i}}\,d\theta_{-i}.
                                                                    \tag{6}
$$
更准确地，左界对任意 $C_i(\theta_{-i})$ 所得的 $(R_i+C_i)/\rho$ 都成立，因为
$\int (R_i+C_i)x_i^{-1}d\theta_i=H_i$。上界直接用上一节。若 $m_i>0$，右侧的积分除以 $\mathcal Z m_i^2$ 就是 (3) 的概率边缘相对原边缘的密度模方均值。

在[中段输运](../infrared/hodge.md#两个不同平面的整体旋转)的有限柱中，对 $T,Y$ 面先固定其余分量，平面半径为 $r_i^*$，在条件图中取 $K_{ij}=J_{ij}r_i^*r_j^*$，$K_{i0}=bL_i r_i^*$。对 $U,Y$ 面另做一次，场取 $bR_i r_i^*$，此处 $R$ 是右端的场表。每个条件速度在原球面上的长度为 $r_i^*|v_i|$。给定其余分量后 (5) 对只读中段的光滑测试成立，再对这些分量积分即可。两次分别有
$$
         \sum_{i\in B}\mathbb E[r_i^*v_i]
               \le C_\beta\sum_{i\in B}\mathbb E T_i,\qquad
         \sum_{i\in B}\mathbb E[r_i^*v_i]
               \le C_\beta\sum_{i\in B}\mathbb E U_i .
$$
两式左侧分别用各自的条件图。若在该文 (6) 的样本上，能把左侧各项改成 $(r_i^*v_i)^2$ 而只损失固定因子，则由该文 (7) 排除精确中心异常。

## 强键路径

(6) 不能对一般有界耦合图自动给出一阶磁化上界。取路径 $0,1,\ldots,L$，每条边强度 $K$ 固定，令 $i=L$。在 (3) 中只保留最短路，各 $t_j\in[1/4,1/2]$。各角位移的 Poisson 密度相对角概率有固定正常数下界。再限制每个 $\theta_j+\alpha_j$ 落在 $[-\pi/6,\pi/6]$，该事件的条件概率至少为 $c^L$。每条边的新指数至少是 $K/8$。故在所有角配置上，
$$
                      H_L\ge(c' K e^{K/8})^L .
$$
写 $I_0(K)=\int e^{K\cos\theta}\,d\theta$，有 $\mathcal Z=I_0(K)^L$，
$\rho_{-L}=I_0(K)\exp(K\sum_{j=1}^{L-1}\cos(\theta_j-\theta_{j-1}))$。因角差变换保积概率，
$$
            \frac1{\mathcal Z}\int \rho_{-L}^{-1}\,d\theta_{-L}
                                  =I_0(K)^{-2}.
$$
对任意充分大而固定的 $K$，(6) 的左界于是随 $L$ 指数发散，哪怕逐点最优化 $C_L$。这里反驳的是所选未配端速度的二阶上界；一般散度解还可改变各点的一次频率。
