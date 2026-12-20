# 指定温度的一荷检验只用分离的能量二点

取三维最近邻零场 XY 的自由极限，$\beta_\chi\le\beta\le\beta_m$。本页在一个指定温度讨论[混合远端的行列式](exception.md)，不使用任何温度满测集结论。令
$$
 \begin{aligned}
 G(x)&=\mu_\beta(z_0\bar z_x),\qquad
 X_R=\sum_{x\in Q_R}G(x),\qquad a_R=X_R/R^3,\qquad
 K(n)=\mu_\beta(z_0^2\bar z_{n e_1}^2),\\
 E_j(x)&=\cos(\theta_x-\theta_{x+e_j}),\qquad
 L(n)=\max_{1\le i,j\le3}
      \operatorname{Cov}(E_j(0),E_j(n e_i)).
 \end{aligned}
$$
$L(n)$ 的两条边始终平行。本文为研究推导，尚待复核。

## 结论

设一列 $R\to\infty$ 满足
$$
 \frac{X_r}{X_R}\le C(r/R)^\alpha\quad(1\le r\le R),\quad
          \alpha>0,\qquad
             \frac{L(R)}{a_R^2}\longrightarrow0 .                      \tag{1}
$$
则可再取一列，使[一荷的平均秩一与局部磁投影 (1)–(2)](exception.md#结论)在该列成立。即任意有限支撑一荷 $p,q$ 均有正系数 $b_p,b_q$，沿同一列
$$
 \frac1{X_R}\sum_{x\in Q_R}
       \frac{|c(p-\tau_x q)-b_pb_q G(x)|^2}{G(x)}
                         \longrightarrow0 ,                          \tag{2}
$$
并且每个固定有界局部 Borel 读数的磁窗定标中心化和，在所有有限阶矩下只剩原始自旋两个分量的线性组合。系数在这里可以依赖尺度子列。测试也允许支撑在任意固定倍数的 $Q_R$ 中。

在 $\beta=\beta_\chi$ 可取二进纪录，即 $X_R/R^{3/2}$ 不小于此前全部二进值。由[严格端点](../large-charge/strictendpoint.md)，纪录无界，沿其取 $X_R/R^{3/2}\to\infty$，且自动有 (1) 的第一条，$\alpha=3/2$。此时以下任一条件即足以抽出上述子列。

* 沿某列这样的纪录有 $R^3 L(R)$ 有界。特别地，若最近邻能量的平移协方差绝对可和，则可用[分离远尾](../infrared/neutral.md#三维点态及全部远尾)的证明得到 $R^3L(R)\to0$。
* 沿某列这样的纪录有 $K(R)=o(G(R e_1)^2)$。

第二条使用[近邻能量与二荷比较](../embedding/energy.md#对邻边的结论)。反过来，若在指定端点没有任何满足 (2) 及其局部投影结论的子列，则在全部充分大的上述纪录上必有
$$
       L(R)\asymp K(R)\asymp G(R e_1)^2\asymp a_R^2,
                    \qquad R^3 L(R)\longrightarrow\infty .             \tag{3}
$$
没有断言能量可和，也没有在此排除 (3)。

## 纪录上的固定倍率

在 (1) 的第一条下，对每个固定 $0<\eta<1<B$ 有
$$
                G(x)\asymp_{\eta,B} a_R
                    \quad(\eta R\le |x|_\infty\le B R).              \tag{4}
$$
上界由[位置比较](../infrared/scale.md)在 $Q_R$ 内求和。下界取固定小数 $\delta>0$ 使 $X_{\lfloor\delta R\rfloor}\le X_R/2$。外层的质量给出 $G(\lfloor\delta R\rfloor e_1)\ge c a_R$，半径一半处有上界 $C_\delta a_R$，轴向对数凸性把下界传到 $3BR$，再用位置比较。

由 (1)、(4)，在每个固定正倍率 $\lambda$ 和每个固定有界的整数位移 $u$ 上还有
$$
                   L(\lfloor\lambda R\rfloor+u)=o_\lambda(a_R^2).
                                                                       \tag{5}
$$
确实对每一对 $i,j$，能量的轴向自配对在离开边支撑后不负、不增且对数凸。可以沿 $i$ 方向作正转移，把中心化键能作为插入。若 $i=j$，反射对调一条边的两端，余弦不变，净空带相差固定一步。若 $i\ne j$，读数只占一层。$\lambda>1$ 用不增性。$0<\lambda\le1$ 时在 $\lfloor\lambda R/2\rfloor$ 与 $R$ 间作对数凸插值，前者的上界由 $L(n)\lesssim K(n)\le2G(n e_1)^2$ 及 (4) 给出。插值中 $R$ 处的权有固定正下界。若该位移已在 $R$ 之外直接用不增性。

## 避开近距离项的行列式

固定相邻一荷模板 $p,p'$，差 $d=p-p'$ 为一条近邻键。对任意固定一荷 $q$，按[混合远端 (4)](exception.md#一端是单点与模板的混合)写
$$
 r(x)=\frac{c(p-x)}{c(p'-x)},\qquad
 r_q(y)=\frac{c(p-\tau_y q)}{c(p'-\tau_y q)}.
$$
两个比值有统一的正上下界。给定 $\eta,B$，若 $x,y\in Q_{\lceil BR\rceil}$ 位于同一面带，即存在 $i$ 和符号 $\sigma$ 使 $\sigma x_i,\sigma y_i\ge\eta R$，则
$$
       \operatorname{Cov}(C_d,C_{x-\tau_y q})=o_{\eta,B}(a_R^2).
                                                                       \tag{6}
$$
在 $\sigma t_i=\lfloor\eta R/2\rfloor$ 作反射 Cauchy–Schwarz，测试先中心化。近端镜像平方范数由 (5) 是 $o(a_R^2)$。另一端的镜像平方范数是 $O(a_R^2)$。事实上 $C_{x-\tau_y q}$ 展成固定次数的实分量单项式，每项总次数为偶数。与镜像的协方差由[两组分量的配对上界](../os/cluster.md#结论)至少付两条跨面二点，每条都由 (4) 控制，常数可依赖模板与 $\eta,B$。这证明了 (6)，允许 $x,y$ 重合或相距很近。

代入行列式并用 (4)，得
$$
      |r(x)-r_q(y)|=o_{\eta,B}(1)
$$
在任意同面带上一致。对于 $q=\delta_0$，这说明 $r$ 在每条面带上的振幅趋零。任意两条不相反的面带相交，相反面带可经第三方向相接。再取回原 $q$，得到整个 $\eta R\le |y|_\infty\le BR$ 上
$$
                   r_q(y)-r(R e_1)\longrightarrow0                  \tag{7}
$$
一致成立。比值正上下界、可数模板和对角选取给出一列共同收敛的 $r(R e_1)$。对各模板沿有限条相邻路径相乘，正如[比值的确定](exception.md#确定比值)，得到 $b_p$ 和双端因子化。在内盒只用比值有界及 $X_{\lfloor\eta R\rfloor}/X_R\lesssim\eta^\alpha$，再令 $\eta\downarrow0$，证明 (2)。同样证明适用于 $Q_{\lceil BR\rceil}$，分母可保留 $X_R$。最后按[局部磁投影](exception.md#确定比值)用[一般局部荷的行和](local.md)以及[自旋反号偶的行和](even.md)即可。此处具体使用的输入全部在指定温度成立。

这个论证避免了把内盒中同时接近两端的能量项放入整体 Cauchy–Schwarz，故只要求分离点值 (1)。失败分支 (3) 的意义是，单独从高频接触处来的大热容不够阻断上述投影，还必须在分离距离上既有大能量二点又有大二荷二点。

## 只测普通体磁场的另一个充分条件

仍在指定的 $\beta_\chi\le\beta\le\beta_m$ 上。对原点的一条正向近邻键 $e$，置
$$
     S_R=\sum_{x,y\in Q_R}\operatorname{Cov}(C_e,C_{x-y}),\qquad
     h_R=(R^3 X_R)^{-1/2},\qquad
     \Delta(h)=\mu_{\beta,h} C_e-\mu_{\beta,0}C_e .
$$
由立方对称，$S_R$ 不依赖三根正坐标轴的选择。下面证明，在任意一列 $R\to\infty$ 上，
$$
 \boxed{\quad
 \Delta(h_R)=o(X_R/R^3)
 \quad\Longrightarrow\quad S_R=o(X_R^2)
 \quad\Longrightarrow\quad
 \text{可抽出满足 (2) 及局部磁投影的子列}.
 \quad}                                                             \tag{8}
$$
这次不需要先取纪录，也无温度例外集。故若没有任何这样的尺度子列，则对全部充分大 $R$，
$$
       S_R\asymp X_R^2,\qquad \Delta(h_R)\gtrsim X_R/R^3.              \tag{9}
$$

### 固定局部增强不改变二点的量级

若只给固定有限条普通近邻键增强有界的量，所得点积 $G'$ 满足
$$
                 G'(u,v)\le C G(u-v)
$$
对所有位置成立，常数仅依赖原逆温度与所加耦合的总量。在有限图上对一条键 $i,j$ 求导，二点导数由跨组配对上界至多为
$$
       [G'(u,i)G'(j,v)+G'(u,j)G'(i,v)]/2 .
$$
沿增强过程 $G'(i,j)$ 至少为原孤边正下界。由[三角乘积](../infrared/charged.md)，$G'(j,v)\le C G'(i,v)$ 且 $G'(u,i)G'(i,v)\le G'(u,v)$。另一项同理。对数积分即得结论。所有应用先在大有限盒取极限。

### 将一端的固定模板去掉

在[混合远端行列式](exception.md#一端是单点与模板的混合)中，近端是固定近邻差 $d$，远端为 $x$ 和任意固定一荷 $\tau_y q$。取固定近邻键和 $W_y$，使 $e^{W_y}$ 的余弦展开含 $C_{\tau_y q-y}$，各系数非负。若 $q$ 只是原点单位荷，直接取 $W_y=0$。设 $H_t(d;x,y)$ 为在原图上加 $tW_y$ 后 $C_d$ 与 $C_{x-y}$ 的协方差。余弦乘积展开、Ginibre 和分母还原给
$$
 \begin{aligned}
 \operatorname{Cov}(C_d,C_{x-\tau_y q})
 &\le C\operatorname{Cov}(C_d,C_{x-y}e^{W_y})\\
 &= C\big[\mu(e^{W_y})H_1(d;x,y)
       +\mu_{W_y}(C_{x-y})\operatorname{Cov}(C_d,e^{W_y})\big].
 \end{aligned}
$$
第二行的下标 $W_y$ 表示只加该局部增强。对未归一化的键协方差用逐系数 Cauchy–Schwarz，如[双端增强](../infrared/neutral.md#双端增强移到单端)，取 $t_*>1$ 使 $(\beta+1)^2\le\beta(\beta+t_*)$，即得
$$
 H_1(d;x,y)\le C\sqrt{H_0(d;x,y)H_{t_*}(d;x,y)}
      \le C\sqrt{H_0(d;x,y)G(x)G(y)}.
$$
此处固定 $d$ 可以不在原点，移动有界距离用三角乘积。末步用上一节的二点比较及跨组配对。又沿 $W_y$ 积分，使用同一比较，得到
$$
       \operatorname{Cov}(C_d,e^{W_y})\le C G(y)^2,\qquad
       \mu_{W_y}(C_{x-y})\le C G(x-y).
$$
因此
$$
 \sum_{x,y\in Q_R}\operatorname{Cov}(C_d,C_{x-\tau_y q})
 \le C X_R\sqrt{S_{R+c_d}}+C X_R\sum_{y\in Q_R} G(y)^2 .                \tag{10}
$$
若 $d$ 在原点，则可取 $c_d=0$。一般情形只须把它平移回原点，故 $c_d$ 固定。也可从一开始将左边的盒半径改为 $\lfloor R/2\rfloor$ 而在右边用 $S_R$。

如果 $S_R=o(X_R^2)$，可以直接在 (10) 用 $S_{R+c_d}=o(X_R^2)$。事实上新增位置的总和至多为 $C X_R(X_{R+c_d}-X_R)$，由跨组配对得到。最后的盒和差至多 $C_{c_d}R^2G(R e_1)=O(X_R/R)$。另一项由 $G\to0$ 得到 $\sum_{Q_R}G^2=o(X_R)$。于是混合远端的全部 $V_R$ 沿该列趋零。单端平均比值用可数对角选出同时收敛的子列，再按[比值的确定](exception.md#确定比值)得到 (2)。局部磁投影检验需要点对之差留在 $Q_R$，可先在边长不超过 $R$ 的小块上应用，再平移并把固定倍大盒切成有界多个这样的小块，使用三角不等式。系数都来自同一列的 (2)。

### 在盒内加场

最后记 $W=\sum_{x\in Q_R} X_x$，仅在 $Q_R$ 内施加 $h_R$。由[分量 Wick 上界](../os/cluster.md#分量不等式)，
$$
       \mu_0 e^{h_R W}\le\exp[h_R^2\mu_0 W^2/2]\le C.
$$
指数展开中每项同 $C_e$ 的协方差均非负，保留二阶并用零场旋转不变性，
$$
 \Delta(h_R)\ge
  \frac{\operatorname{Cov}_{\mu_0}(C_e,e^{h_R W})}{\mu_0 e^{h_R W}}
       \ge c h_R^2 S_R .
$$
第一步是把场从盒内增至全格的 Ginibre 比较。结合 (10) 即证 (8)，而 $S_R\le C X_R^2$ 只需普通跨组配对。这样 (9) 把所有局部模板的障碍压缩到一条近邻键对普通磁窗平方的响应。尚未在指定温度排除该响应与 Wick 上界同阶的情况。
