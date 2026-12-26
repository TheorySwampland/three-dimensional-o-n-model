# 高斯输入下换层余项的任意固定阶范数

**研究推导，待复核。** 使用[三个严格指数](reserve.md)的三维临界自由 XY、普通过去界 $29/20$、当前协方差 $G=G_R$、表 $M,W,\Delta,R_i,U_{ij}$ 和
$$
 a=17/50,\qquad b=18/25 .
$$
取 $k=t^2 w G w$，$w$ 为固定非负有界紧支窗，$\gamma$ 为协方差 $k$ 的高斯，$Z_k=\det(1-G k)^{-1/2}$。给定任意固定 $2\le p<\infty$，下面只要求
$$
             |t|\|\sqrt w G\sqrt w\|\le c_p                         \tag{1}
$$
中的 $c_p>0$ 充分小，仅依赖 $p$。其余常数可依赖固定窗、紧盒及 $t$ 的上界。所有宽窗均非负且密度一致有界。点、积分和宽窗都限于同一固定紧盒。记
$$
                  N_p(V)=\|\Phi_V(\gamma)/Z_k\|_p.
$$

## 结论

对至多两枚宽窗组成的表 $F$，有
$$
                    N_p(\Delta_F)\lesssim D^a.                      \tag{2}
$$
对 $V_{ij}=(U_{ij})_F$，或者 $V_{ij}=\Delta_{ig}$（$g$ 为一枚宽窗或空表，读数与 $j$ 无关），有
$$
    N_p(V_{ij})^2\le C D^{1/100}+v(i,j),
               \qquad v\ge0,\qquad \iint v\lesssim D^{7/10}.        \tag{3}
$$
此外 $N_p(V_{ij})\lesssim1$ 一致成立，允许再添任意固定枚数的宽窗。常数可以依赖所添枚数。

## 两份高斯的配对

对向量值磁表读数 $P(\gamma)$，记 $\mathcal E_c\langle P(\gamma),P(\gamma')\rangle$ 为两份变量的 Wick 和，各自协方差 $k$，跨份边取 $ck$，$c>0$。当 $c>1$ 时这里只作配对，不要求存在这种联合高斯律。对某个仅依赖 $p$ 的 $c\ge1$，有
$$
     \|\,|P(\gamma)|\,\|_p^2\le
                  2\mathcal E_c\langle P(\gamma),P(\gamma')\rangle .
                                                                    \tag{4}
$$
可先取有限多项式及偶数 $p$。将变量写成标准高斯的线性变换，在 Wick 次数 $m$ 上，每份系数张量的 Hilbert 范数记作 $L_m$，已在 $m$ 个输入上对称。$p$ 次矩按 Wick 规则展开，没有同一张量内的配对。每个收缩至多为 $L_m^p$，由对每条配对指标依次用 Cauchy 得到，每个指标恰属两个张量。输出指标按 $p/2$ 对匹配。故该次数的 $p$ 范数至多为 $((mp-1)!!)^{1/p}L_m\le(ep)^{m/2}\sqrt{m!}L_m$。而 (4) 的右边除以二为 $\sum c^m m! L_m^2$。取 $c=2ep$ 再用 Cauchy 即可。用于非负系数表的标量或以非负核配对的向量时，用原幂级数截断，右侧由全级数支配，左侧用 Fatou。以下收敛性同时由逐项的高斯求和给出。

置
$$
       \widehat S=G(1-kG)^{-1},\qquad
       k_*=k+c^2 k\widehat S k,\qquad D_*=c k\widehat S .
$$
在第二表中把无外腿部分换成 $W$。对任一非负表 $T$、第二表额外外腿 $J$，有
$$
 \mathcal E_c[\Phi_T(\gamma)\Phi_{W_J}(\gamma')]
  = Z_k\sum_{\pi}\prod_{uv\in\pi}\widehat S_{uv}
        \int\prod_{v\notin\pi} D_*(x_v,v)\,
                   \mathbb E_{k_*}\Phi_{T_{(x_v:v\notin\pi)}}\prod dx_v .
                                                                    \tag{5}
$$
$\pi$ 遍历 $J$ 的部分配对，$v\notin\pi$ 指未配标签，$\mathbb E_{k_*}$ 代入协方差 $k_*$ 的高斯。确实，先求和仅涉及第二表的真空圈，给 $Z_k$。其余第二表内的链，连接两枚额外外腿给 $\widehat S$，连接一枚跨份边和一枚额外外腿给 $D_*$，连接两枚跨份边给 $c^2 k\widehat S k$，加回原本的 $k$ 即为 $k_*$。也可对两边都添加实线性源后作高斯配方，先在 $0<c<1$ 用联合高斯积分，再以非负幂级数延至许可的 $c$。若第二表换为 $W_{ij,J}-G_{ij}W_J$，则只将 $i,j$ 直接互配的权改为 $\widehat S_{ij}-G_{ij}$。

当 (1) 的常数充分小时，$\|G^{1/2} k_* G^{1/2}\|\le1/2$，而且
$$
 Z_{k_*}/Z_k\lesssim1,\qquad
  k\widehat S k\lesssim1,\quad \widehat S-G\lesssim1,\quad
    D_*(x,y)\lesssim 1+(|x-y|+R^{-1})^{-1/10}.                       \tag{6}
$$
第一项由二次迹控制，具体令 $J=G^{1/2}kG^{1/2}$，则 $G^{1/2}(k_*-k)G^{1/2}=c^2 J^2(1-J)^{-1}$ 的迹有界。中间两项用[单层的三重卷积](reserve.md#单层估计的指数)，末项对 $G^2$ 的卷积核以两点间距分档，$2\rho-3=1/10$。故 $k_*$ 符合[三个严格指数](reserve.md)的全部核条件。

## 减去高斯导数

用 $\|z\|_k=\sqrt{\langle z,kz\rangle}$。取向量表 $R=(R_i)_i$，由 (4) 及逐项 $0\le R_j\le W_j$，有
$$
 \begin{aligned}
   \|\,\|\Phi_R(\gamma)\|_k/Z_k\,\|_p^2
   &\le 2 Z_k^{-2}\iint k(i,j)
        \mathcal E_c[\Phi_{R_i}(\gamma)\Phi_{W_j}(\gamma')]\,di\,dj\\
   &\lesssim Z_k^{-1}\iint(k\widehat S k)(x,i)
                 \mathbb E_{k_*}\Phi_{(R_i)_x}\,di\,dx
       \lesssim D^b .                                                \tag{7}
 \end{aligned}
$$
第二行用 (5) 与[一枚减去配对的腿](reserve.md#一枚减去高斯配对的腿)。同理对宽窗 $f$ 有 $N_p(R_f)\lesssim D^{b/2}$。还有
$N_p((R_f)_g)\lesssim D^{b/2}$，此处第二表放大为 $W_{fg}$，需要的只是
$$
   Z_{k_*}^{-1}\,\mathbb E_{k_*}\Phi_{(R_f)_{ghl}}\lesssim D^b
$$
对四枚宽窗成立。事实上 $\Phi_{R_f}=(G\gamma)_f\Phi_M-\Phi_{M_f}$。依次对三枚额外标签求导，余下 $G\gamma$ 再作一次高斯分部。除以单层配分，得到
$$
 \sum_{\rm cyc} [(1-G k_*)E]_{fg}\,S(h,l)
          -[(1-G k_*)\kappa_4](f,g,h,l),
$$
其中 $S$ 是按 $e^{Xk_*X/2}$ 增权后的协方差，$E=G(1-k_*G)^{-1}-S$，最后的算子作用在首腿。用[单层比较 (3)](reserve.md#单层估计的指数)和宽窗四阶界即可。

令 $Q=\Phi_W/Z_k$，$T=\Phi_\Delta/\Phi_W$。在 (1) 取更小常数后，$Q,Q^{-1}$ 有所需的任意预先指定阶数的一致矩界。由
$\Phi_W(\gamma)=\exp(\langle\gamma,G\gamma\rangle/2)$ 展开行列式，线性迹相消，余项至多付常数乘 $\operatorname{Tr}J^2$。而
$$
                 \nabla T=\Phi_R/\Phi_W .
$$
由 (7) 和 Hölder，对预先指定的阶数有 $\|T-\mathbb E T\|_p\lesssim D^{b/2}$。这里直接将两份独立高斯沿四分之一圆相连，路径每处的速度与当前位置独立同律，积分导数并用 Jensen 即给 $C_p\|\,\|\nabla T\|_k\,\|_p$。由 $\mathbb E Q=1$、$\mathbb E Q T=O(D^a)$ 及 $b/2>a$，有 $|\mathbb E T|\lesssim D^a$。所以 $\|Q T\|_p\lesssim D^a$。由
$$
 \Phi_{\Delta_f}=(G\gamma)_f\Phi_\Delta+\Phi_{R_f},\qquad
 \Phi_{\Delta_{fg}}=G(f,g)\Phi_\Delta
              +(G\gamma)_f\Phi_{\Delta_g}+\Phi_{(R_f)_g}
$$
得到 (2)。这里只须有限次提高 (7) 所要求的阶数。

## 两枚固定位置的例外体积

现取 $V_{ij}=(U_{ij})_F$。在 (4) 中把第二表放大到 $W_{ij,F}-G_{ij}W_F$，用 (5)。在 (5) 右端，第二表的所有配对权有界，因为 $i,j$ 互配只取差，其余均有宽窗。若第一表也换为对应的 Wick 差，整个式子除以 $Z_k^2$ 一致有界。确实，在 $k_*$ 的增权高斯上，第一表的 $i,j$ 互配同样去掉裸 $G_{ij}$，额外的 $x_v$ 只需与某枚点、宽窗或另一额外标签相连。由 (6)，
$$
     \sup_{u,v}\int (1+D_*(x,v)^2)(1+G(x,u))\,dx\lesssim1
$$
因为 $2/10+\rho<3$。因而若任一 $D_*$ 超过 $D^{-1/100}$，放大第一表并在该因子改用 $D^{1/100} D_*^2$，这一部分已至多为 $C D^{1/100}$。未配的宽窗卷积 $D_*$ 后自动有界，不计入该截断。该论证对任意固定数目的额外宽窗也说明了结论中的一致有界性。

余下至多两枚 $D_*$ 会各损失 $D^{-1/100}$。把这些未配位置 $x_v$ 分别在整个盒上积分，故额外标签此时均为宽窗。在 $\mathbb E_{k_*}\Phi_{(U_{ij})_H}/Z_{k_*}$ 中，对任意固定数目的非负宽窗 $H$，令 $\widehat W$ 为增权高斯配对和，$M_*$ 为增权真实磁矩，$m=\mathbb E_{k_*}\Phi_\Delta/Z_{k_*}$。则该读数为
$$
   m[\widehat W(ijH)-G_{ij}\widehat W(H)]
   +(1-m)[\widehat W(ijH)-G_{ij}\widehat W(H)
                           -M_*(ijH)+G_{ij}M_*(H)] .                  \tag{8}
$$
首项逐点 $O(D^a)$。末个方括号非负，因 $G\le S\le G(1-k_*G)^{-1}$ 逐项成立，前一比较用 Ginibre，后一比较见[无外腿的收缩](reserve.md#无外腿的收缩)。且
$M_*(ijH)-G_{ij}M_*(H)$ 是 $(S_{ij}-G_{ij})M_*(H)$ 加一份跨组协方差，用[两枚标号组的常数一](easy.md#有限图界)即得。末个方括号在 $i,j$ 上积分至多 $C D^b$。事实上只保留 $\widehat W(ijH)-M_*(ijH)$ 即可，所有腿都已是宽窗，协方差误差为 $O(D^b)$，四阶以上各累积量均为 $O(D)$，由[单层传播](hybrid.md#相对传播)及[严格指数](reserve.md#单层估计的指数)给出。代回 (5)，$b-2/100=7/10$，即证 (3)。

对 $V_{ij}=\Delta_{ig}$，两表均没有 $j$，第二表放大到 $W_{ig}$。第一表在 (8) 去掉两项 $G_{ij}$ 并以 $g$ 替代 $j$（空表时删去该腿），各估计相同，至多一枚未配位置需截断。奇数标签组成的读数在中心高斯下为零。由此得到全部结论。
