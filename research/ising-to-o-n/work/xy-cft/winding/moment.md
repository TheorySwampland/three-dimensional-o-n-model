# 同时提取任意有界次数多项式的分离系数

**条件原格定理，研究推导待复核。** 采用[局部测试](bath.md)的三维最近邻 $\beta_\chi$ 全格零场自由 XY、W 和 H。$S=\sqrt2\,s$，$a_l^2=X_l/l^3$。令 $k\ge2$ 固定，$F$ 是全格任意有限点集上次数至多 $k$ 的实磁多项式。将其最高次项写作
$$
                \sum_{\mathbf x,\mathbf a} f_{\mathbf a}(\mathbf x)
                           \prod_{j=1}^k S_{x_j}^{a_j}
$$
其中 $f$ 对位置和颜色成对置换对称，$x_j\in\mathbb Z^3$，$a_j=1,2$。允许重合点和任意低次项。以下仅测试所有 $k$ 个位置都互异的系数，此处没有单位圆关系带来的表示歧义。

## 结论

取常数 $0<b<B<\infty$，对二进长度 $l\ge1$ 及 $z\in l\mathbb Z^3$，允许任选择一张实或复测试表 $h_{l,z}$，支在
$$
           |x_i-z|_\infty\le B l,\qquad
           |x_i-x_j|_\infty\ge b l\quad(i\ne j).
$$
设在整个格上有
$$
               \|h\|_{l,m}=\max_{|\alpha|\le m}
                    l^{|\alpha|}\|\nabla^\alpha h\|_\infty\le1 ,
                  \qquad m>k(3-p_-)/2,
$$
其中 $\nabla$ 为单位格差，$m$ 为固定整数，$p_->1$ 如[两尺度假设 (1)](bath.md)。则
$$
   \boxed{\quad
      \sum_{l,z}\left|a_l^k
            \sum_{\mathbf x,\mathbf a} f_{\mathbf a}(\mathbf x)
                                 h_{l,z;\mathbf a}(\mathbf x)\right|^2
                                          \le C_{k,b,B,m}\operatorname{Var} F .
       \quad}                                                       \tag{1}
$$
可以在平方和的每项内对允许的测试独立取上确界。系数支在一个平面或立方体表面时同样成立，直接向全格补零。对 $k=2$ 可取 $m=2$，证明只需[任意块最大相关](../../continuity/maximal.md)和[局部测试](bath.md)，不需整个外部的幂次混合。

## 给每条腿取一个有条件抵消的块

固定 $l,z$，略去下标。取整数 $r$ 至少为[局部测试](bath.md)起用的长度，且 $r\le\epsilon l$，$\epsilon$ 充分小。对中心表 $\mathbf x$，把该文 (2) 的 $W_{c_j}$ 放在 $x_j+Q_r$，写为 $W_{x_j,c_j}$。以下都令各中心间距至少 $b l/2$。用该文的 $w_c^a(u)$ 定义矩阵
$$
 \begin{split}
      K_{\mathbf u}(\mathbf x)_{\mathbf a,\mathbf c}
          &=(r^3 a_r)^{-k}
               E\prod_{j=1}^k \tau_{x_j} w_{c_j}^{a_j}(u_j),
                     \qquad u_j\in Q_r,\\
      T(\mathbf x)&=\sum_{\mathbf u}K_{\mathbf u}(\mathbf x).
 \end{split}                                                       \tag{2}
$$
给定各立方体的公共外部，内部互相独立。每个 $W$ 都有条件均值零，而 $F$ 的次数不超过块数。故所有有贡献的项恰在各块有一枚腿。得到
$$
       E\left[F\prod_j W_{x_j,c_j}\right]
              =k!(r^3 a_r)^k\sum_{\mathbf u,\mathbf a}
                             f_{\mathbf a}(\mathbf x+\mathbf u)
                                  K_{\mathbf u}(\mathbf x)_{\mathbf a,\mathbf c}.
                                                                    \tag{3}
$$
这一步未对处于小间距的其它系数作任何范数假设。

取 $\epsilon$ 小，有 $\|T(\mathbf x)-I\|\le1/2$。事实上每个归一化响应总和是支在半径 $r+1$ 内的一致有界局部函数，期望为相应的 Kronecker 符号。用[整个外部下的总变差 (1)](../entropy/entire.md)逐组分开即可。当 $k=2$ 时直接用上述最大相关。对任一固定 $t\ge0$，
$$
       \sum_{\mathbf u}\|K_{\mathbf u}\|_{l,t}\le C_t,\qquad
       \|T^{-1}\|_{l,t}\le C_t .                                    \tag{4}
$$
在 (4) 只取各中心间距至少 $b l/2$ 的部分，固定阶格差可在稍放宽的区域中计算。由[整组位置的分离解析图](../../ward/flux/chart.md#结论)，每个格差按 $1/l$ 计费，其余费用至多为各个局部函数一致范数之积乘固定常数。对 $\mathbf u$ 求和用[局部响应 (3)](bath.md#结论)。逆矩阵用差分乘积法则或逐次差分 $T T^{-1}=I$。

## 逐次消去响应误差

设 $h$ 有如上支撑，可容许小固定比例的加厚。定义随机变量及其作用后的测试表
$$
 \begin{aligned}
       V_r(h)&=\frac{a_l^k}{k!(r^3 a_r)^k}
             \sum_{\mathbf x,\mathbf c}
                [T(\mathbf x)^{-1} h(\mathbf x)]_{\mathbf c}
                       \prod_j W_{x_j,c_j},\\
       (L_r h)(\mathbf y)&=\sum_{\mathbf u}
              (K_{\mathbf u}T^{-1}h)(\mathbf y-\mathbf u).
 \end{aligned}
$$
由 (3)，$E[F V_r(h)] = a_l^k\sum f L_r h$，配对仅作双线性求和。$V_r(h)$ 均值零，且
$$
           \|V_r(h)\|_2
                 \le C(l/r)^{k(3-p_-)/2}\|h\|_\infty .            \tag{5}
$$
确实各乘积的二阶矩由 Hölder 和 (2) 的局部矩界控制。两项的乘积均值非零，要求每个立方体都碰到另一项中至少一个立方体的加厚一格，否则先给定该立方体的外部即可。因各项内部间隔充分大，必须两两匹配。给定一项，另一项的中心表至多 $C_k r^{3k}$ 种。共有 $O(l^{3k})$ 项，代入归一化并用 $a_l/a_r\lesssim (r/l)^{p_-/2}$ 即得。

令 $D_r=I-L_r$。由 $\sum K_{\mathbf u} T^{-1}=I$，(4) 及格差望远镜，
$$
  \|D_r h\|_{l,t}\le C_t\|h\|_{l,t},\qquad
  \|D_r h\|_{l,t}\le C_t(r/l)\|h\|_{l,t+1}.                          \tag{6}
$$
每次作用至多加厚 $r$。第一式避免反复损失导数，第二式使用**给定中心表**上的完整响应求逆，故误差能带上 $r/l$。

取大常数 $K>2$，用 $r_j=\lfloor\epsilon l K^{-j}\rfloor$，从 $j=0$ 用到最后一个允许的 $J$。置 $h_0=h,\ h_{j+1}=D_{r_j}^m h_j$。取 $\epsilon$ 小使全部加厚不超过 $b l/10$。有
$$
     \|h_{j+1}\|_{l,m}\le C_0^{j+1},\qquad
     \|h_{j+1}\|_\infty\le C_0^{j+1}(r_j/l)^m .
$$
用 $\sum_{a=0}^{m-1}V_{r_j}(D_{r_j}^a h_j)$ 实现 $h_j-h_{j+1}$。由 (5)、(6) 和 $m>k(3-p_-)/2$，选固定 $K$ 足够大，各步二阶范数之和一致有界。

最后的 $h_{J+1}$ 直接用单点条件密度提取。对互不相邻的 $k$ 个点，用 $S_{x_j}^{c_j}/p_{x_j}$ 代替 $W_{x_j,c_j}$，其中 $p_x$ 是给定所有其它点时相对 Haar 的密度。此时每个响应都恰为单位矩阵，条件均值零。只要 $l$ 充分大，中心间距就允许这样做，(5) 的 $r=1$ 代价为 $C l^{k(3-p_-)/2}$，乘上末项的一致范数仍有界，因为 $r_J$ 介于起用长度和该长度的固定倍数之间。对有界 $l$，直接用所选 $k$ 个不同点的**联合**条件密度作分母，以各点 $S_{x_j}^{c_j}$ 的乘积作分子，Haar 积分仍按最高次精准提取。至此得到均值零的 $V_{l,z}$，满足
$$
           E[F V_{l,z}]=a_l^k\sum f h_{l,z},
                       \qquad \|V_{l,z}\|_2\le C .                 \tag{7}
$$

## 跨尺度正交

不同 $l,z$ 的 $V_{l,z}$ 无须逐项求和费用。每个大尺度项都含 $k\ge2$ 个彼此相距至少 $b l/2$ 的条件均值零块，各块半径至多 $\epsilon l+1$。若另一项的尺度足够小，则它的全部支撑的直径至多 $b l/8$。于是大尺度至少一个块不碰该支撑，其条件抵消给出内积零。尺度可比时，只要中心相距足够远，仍有零内积。小尺度的联合提取同样有均值零且只依赖本地及最近邻。故整张 $(l,z)$ 表的 Gram 矩阵每行只有有界多项非零，各项一致有界。由 (7) 和对偶得到 (1)。
