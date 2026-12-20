# 在同一温度叠加两种弱场辨认磁化率阈值

## 设定

在三维最近邻单位球面铁磁取 $3\le N<\infty$，边长 $L\ge4$ 为偶数，$V=L^3$。固定逆温度 $\beta>0$。记 $X_i$ 为沿第一轴的坐标，$S_X=\sum_i X_i$，$G=\nabla s$ 沿正格边取差。用 $P_\beta(h),M_\beta(h)$ 表示直接在指数中加入 $h S_X$ 后的每点增压和磁化。假设 $m_*(\beta)=0$。

对 $0<t<\beta$，$u>0$，令 $\alpha=\beta-t$。取一份普通零场周期自旋 $s$，逆温度为 $\alpha$，再独立取标准实高斯格边向量 $\eta$ 和格点向量 $\xi$。作两份记录
$$
               Y=tG+\sqrt t\,\eta,\qquad Z=u s+\sqrt u\,\xi .
$$
两份噪声独立，记录共用同一份自旋。比较实场
$$
                       H_1=Z,\qquad H_2=Z+\nabla^*Y .
$$
对两个实场都用**同一个**逆温度 $\beta$ 算热平均。令
$$
 \begin{aligned}
 F_j(v)&=V^{-1}\mathbb E\log
             \frac{Z_{L,\beta}(H_j+v)}{Z_{L,\beta}(H_j)},\\
 D_{j,i}(v)&=\langle s_i\rangle_{\beta,H_j+v}
                      -\langle s_i\rangle_{\beta,H_j},\qquad
 R_j(v)=F_j'(v)=V^{-1}\sum_i \mathbb E[D_{j,i}(v)\cdot e_X].
 \end{aligned}
$$
这里 $Z_{L,\beta}$ 为配分函数，$v$ 表示沿第一轴的均匀场，$e_X$ 是其单位向量。$H_j$ 在求导时保持不变。零处平均为零由同时反号，故 $F_j$ 偶且凸。$F_j,R_j,D_{j,i}$ 都依赖 $L,\beta,t,u$。以下为研究推导。

## 主结论

假设 $m_*(\beta-t)=0$ 对所用的 $t$ 成立。在 $\beta<\beta_{\rm ord}$ 自动满足。先取
$$
                         t=h^{1/6},\qquad h\le u\le2h .
$$
若 $\chi(\beta)=\infty$，则在 $h\downarrow0$ 时，
$$
 \boxed{\qquad
    \frac{F_1(h)}{P_\beta(h)}\to1,\qquad
    \frac{R_1(h)}{M_\beta(h)}\to1,\qquad
    \frac{F_2(h)}{P_\beta(h)}\to0,\qquad
    \frac{R_2(h)}{M_\beta(h)}\to0 .
 \qquad}                                                           \tag{1}
$$
这里和下文的双极限均按每个 $h$ 先取偶周期 $L\to\infty$ 的上、下极限，再送 $h\downarrow0$。结论一致于所给 $u$ 区间。第一对极限即使把 $Z$ 换成不含先验信号的纯高斯 $\sqrt u\,\xi$ 也成立。

反过来，若 $\chi(\beta)<\infty$，对任何 $t,u\to0$ 有
$$
                  R_2(h)\ge c_\beta h,\qquad
                  \frac{R_2(h)}{M_\beta(h)}\ge c'_\beta>0             \tag{2}
$$
对所有充分小的 $h>0$ 和所有 $L$ 成立。因而在固定无磁化内点，(1) 的最后一项已经等价于磁化率发散。两种场在每个固定格点都在任意有限阶均值下趋零。

另有一个逐点均方版本。假设 $\chi(\beta)=\infty$，改取
$$
          t=\left(\frac{h}{M_\beta(h)^2}\right)^{1/6},\qquad
                   u=v h,\quad 1\le v\le2 .                        \tag{3}
$$
仍有 $t\to0$，(1) 的四个极限不变，且
$$
 \boxed{\begin{aligned}
 \lim_{h\downarrow0}\limsup_L
     \int_1^2\frac{\mathbb E|D_{2,0}(h)|^2}{M_\beta(h)^2}\,dv&=0,\\
 \liminf_{h\downarrow0}\liminf_L
     \int_1^2\frac{\mathbb E|D_{1,0}(h)|^2}{M_\beta(h)^2}\,dv&\ge1 .
 \end{aligned}}                                                     \tag{4}
$$
在 (3) 也可用 $P_\beta(h)/h$ 代替 $M_\beta(h)$，若只要一列小场上的结论，则可用下文不含磁化或压强的对数选择。这里不声称 $H_2$ 的噪声在给定 $H_1$ 后仍与原自旋独立。

## 一　高斯平移的反向相对熵

先证一个有限维事实。以 $\gamma$ 表示标准高斯，$A$ 为独立的有界随机向量，其分布任意。$\rho$ 为标准高斯加 $A$ 的律。则
$$
                    D(\gamma\Vert\rho)\le D(\rho\Vert\gamma).       \tag{5}
$$
事实上
$$
          f(y)=\log(d\rho/d\gamma)(y)
              =\log\mathbb E_A e^{A\cdot y-|A|^2/2}
$$
为光滑凸函数。用独立标准布朗运动 $W_s$ 在 $0\le s\le1$ 取 $Y_s=sA+W_s$。给定至 $s$ 的记录，$A$ 的后验密度相对原律正比于 $\exp(A\cdot Y_s-s|A|^2/2)$，因为给定终点后的布朗桥不依赖 $A$。置
$$
   f_s(y)=\log\mathbb E_A e^{A\cdot y-s|A|^2/2},\quad
   v_s=\nabla f_s(Y_s),\quad B_s=Y_s-\int_0^s v_r\,dr .
$$
$v_s$ 是 $A$ 的条件期望鞅，$B_s$ 为记录过滤下的标准布朗运动，因其为连续鞅且括号为 $s I$。$f_s$ 满足 $\partial_s f_s=-(\Delta f_s+|\nabla f_s|^2)/2$，故 Itô 公式给
$$
       D(\rho\Vert\gamma)=\mathbb E f_1(Y_1)
                      =\tfrac12\int_0^1\mathbb E|v_s|^2\,ds .
$$
另一方面，用 $f=f_1$ 的凸性和 $v$ 的鞅性，
$$
 D(\rho\Vert\gamma)+D(\gamma\Vert\rho)
  =\mathbb E[f(Y_1)-f(B_1)]
  \le\mathbb E\left[v_1\cdot\int_0^1 v_s\,ds\right]
  =\int_0^1\mathbb E|v_s|^2\,ds .
$$
这就证明 (5)。上述事实经公共线性缩放可用于协方差 $uI$。

若 $\rho_1,\rho_2$ 都是同一高斯 $\gamma$ 加独立平移的律，第一份平移均值为零，则
$$
          D(\rho_1\Vert\rho_2)
             \le D(\rho_1\Vert\gamma)+D(\rho_2\Vert\gamma).          \tag{6}
$$
因为 $\log(d\rho_2/d\gamma)$ 凸，它在 $\rho_1$ 下的均值由 Jensen 至少为在 $\gamma$ 下的均值，再用 (5)。若第二份平移关于零对称，对第一份平移亦无须均值条件。此时给 $\gamma$ 加固定平移后，凸函数的平均为平移量的偶凸函数，极小值在零。

## 二　单点记录的 $u^{3/2}$ 代价

记 $\rho_{a,v}^u$ 为只用格点记录 $u s+\sqrt u\,\xi$ 的律，自旋取任意正紧区间内逆温度 $a$、均匀场 $v$ 的普通周期律 $\mu$。令 $\gamma_u=\mathcal N(0,u I)$ 及 $\bar s=V^{-1}\sum_i s_i$。对 $0<u\le1$，
$$
 \boxed{\quad
    V^{-1}D(\rho_{a,v}^u\Vert\gamma_u)
         \le C\left(u\,\mu|\bar s|^2+u^{3/2}\right).
 \quad}                                                             \tag{7}
$$
常数不依赖 $v,L$。由 (5)，反向熵满足相同上界。

证明时在格点上用正 Laplace 算子 $D=\nabla^*\nabla$，常数模以外的特征值记作 $\lambda$。把格点记录正交投到 $\lambda>u$ 的高频部分和其余部分，投影分别记 $P_>,P_\le$，后者含常数模。先计算高频相对熵，然后条件于该记录计算其余部分。给定自旋后二者的高斯噪声独立，故余下部分相对熵由混合凸性至多为 $u\,\mu|P_\le s|^2/2$。由[含均匀场的高斯支配](weak.md#二含均匀场的周期高斯支配)，任意零和实测试 $f$ 都有
$$
                 \log\mu e^{f\cdot s}\le (2a)^{-1}f^{\mathsf T}D^{-1}f .
$$
确实用边测试 $\nabla D^{-1} f$ 即可。因此
$$
              \mu|P_\le s|^2/V\le \mu|\bar s|^2+C\sqrt u .
$$

高频部分以 $s'$ 表示另一份独立 $\mu$ 样本。给定真实 $s$，对数似然中的噪声先用 Jensen 再作高斯积分，得到
$$
 \begin{aligned}
 D((P_>)_\#\rho_{a,v}^u\Vert(P_>)_\#\gamma_u)
 &=\mathbb E_{s,\xi}\log\mathbb E_{s'}
     e^{(u s+\sqrt u\,\xi)\cdot P_> s'-u|P_> s'|^2/2}\\
 &\le\mathbb E_s\log\mathbb E_{s'}e^{u(P_>s)\cdot s'}
 \le \frac{u^2}{2a^2}\sum_{\lambda>u}\lambda^{-2}\le C V u^{3/2}.
 \end{aligned}
$$
求和计入内坐标重数。所用两个格和界为
$$
 V^{-1}\sum_{0<\lambda\le u}\lambda^{-1}\le C\sqrt u,\qquad
 V^{-1}\sum_{\lambda>u}\lambda^{-2}\le C u^{-1/2}.
$$
取频率代表 $k$ 在居中立方体，$\lambda\asymp |k|^2/L^2$，每层最大范数 $n$ 有 $O_N(n^2)$ 项，在 $n\asymp L\sqrt u$ 截断即可；若 $L\sqrt u$ 小于一，第一和为空或只涉及有界多层，第二和至多 $CL$。两部分合并给 (7)。

对固定 $a,v$，$\mu|\bar s|^2$ 趋于 $M_a(v)^2$，零场用 $m_*(a)^2$。这里只需上界时，先把全盒平均写成固定半径小盒平均的平移平均，用 Jensen，传局部极限再用遍历定理和[球面分类](../continuity/sphere.md)即可。正场的下界也由 Jensen，零场下界可用[周期红外界](../continuity/periodic.md)，以下只用零场上界。

## 三　同一温度的两个平均增压

只加格点场。因 $|s_i|^2=1$，格点高斯记录的平方补偿为常数，所以
$$
 \frac{d\rho_{\beta,v}^u}{d\gamma_u}(z)
           =e^{-uV/2}\frac{Z_{L,\beta}(z+v)}{Z_{L,\beta}(v)} .
$$
令 $\lambda$ 为 $\rho_{\alpha,0}^u$ 或 $\gamma_u$，由密度比有
$$
 F_1(v)-P_{\beta,L}(v)
   =V^{-1}\left[D(\lambda\Vert\rho_{\beta,0}^u)
                        -D(\lambda\Vert\rho_{\beta,v}^u)\right].
$$
此处对 $\lambda=\gamma_u$ 用不含先验信号的场。由 (6)、(7)，当 $m_*(\alpha)=m_*(\beta)=0$ 时，
$$
 \boxed{\qquad
       \limsup_L |F_1(v)-P_\beta(v)|
                 \le C\left(u^{3/2}+u M_\beta(v)^2\right).
 \qquad}                                                           \tag{8}
$$
尤其在 $0\le v\le2h$、$h\le u\le2h$，右端为 $o(hM_\beta(h))$。确实 $M_\beta(2h)\le2 M_\beta(h)$，且 $M_\beta(h)\to0$，$M_\beta(h)/\sqrt h\to\infty$ 由[不可和的小场下界](field.md)。有限体积中 (7) 的上界对 $u$ 一致，故体积上极限可取在这些 $u$ 的上确界外。这里需要的 $v$ 只有 $h$ 和 $(1\pm\epsilon)h$。用这两侧的割线夹住 $R_1(h)$，再用 $M_\beta(v)$ 不减、$M_\beta(v)/v$ 不增，得
$$
 1-\epsilon\le\liminf_{h\downarrow0}\liminf_L R_1(h)/M_\beta(h)
 \le\limsup_{h\downarrow0}\limsup_L R_1(h)/M_\beta(h)\le1+\epsilon .
$$
送 $\epsilon\downarrow0$ 即得第一种场的两个极限。

再加上格边场。此时在场由同一份 $\alpha$ 自旋生成的真实联合记录中，给定 $(Y,Z)$，自旋后验为 $\beta=\alpha+t$ 下加 $H_2$ 的 Gibbs 律，因为
$$
          -t|G|^2/2=t\sum_{ij}s_i\cdot s_j-3t V
$$
而格点记录只给常数补偿。按[梯度记录的熵损失](exponential.md#五均匀场)，
$$
                     0\le F_2(v)\le C(1+t^{-3})v^2 .               \tag{9}
$$
确实 $V F_2(v)$ 为两份先验 $\mu_{\alpha,0},\mu_{\alpha,v}$ 的相对熵减去两份联合记录的相对熵，这个差由链式法则非负，且至多为只用梯度记录时的差。故由凸性，
$$
                    0\le R_2(h)\le 4 C(1+t^{-3})h .
$$
对 $t=h^{1/6}$ 用 $M_\beta(h)/\sqrt h\to\infty$ 即得 (1)。对 (3) 则 $h/(M_\beta(h)t^3)=\sqrt h$，同样成立。这里从未把 $M_{\beta-t}(h)$ 与 $M_\beta(h)$ 作同阶假设。

## 四　逐点响应与反向判断

记 $K(t,u)$ 为两份先验 $\mu_{\alpha,0},\mu_{\alpha,h}$ 经 $(Y,Z)$ 记录后的相对熵，顺序是零场在前。给定 $Y$ 后只在格点通道用[高斯记录导数式 (8)](tangent.md#三切向信息的温度积分)，再平均给
$$
               \partial_u K(t,u)
                      =\tfrac12\sum_i \mathbb E |D_{2,i}(h)|^2 .
$$
所有操作先在有限图进行，$u$ 在正紧区间内且信号有界。由 (9)，$K(t,2h)-K(t,h)\le C(1+t^{-3})Vh^2$。又原图和联合记录平移不变，故
$$
        \int_1^2\mathbb E|D_{2,0}(h)|^2\,dv
                           \le C(1+t^{-3})h .
$$
取 (3) 后除以 $M_\beta(h)^2$，上界趋零。第一种场用 $\mathbb E|D_{1,0}(h)|^2\ge R_1(h)^2$ 即得 (4)。

最后证明 (2)。给定奇子格的自旋和实场后，偶子格条件独立。对 $0\le v\le h\le1$，若 $|H_{2,i}|\le1$，偶点 $i$ 的单点条件密度支配球面均匀概率的 $e^{-2(6\beta+2)}$ 倍，故该点 $X_i$ 的条件方差至少为 $e^{-2(6\beta+2)}/N$。全方差公式给
$$
 F_2''(v)=V^{-1}\mathbb E\operatorname{Var}_{\beta,H_2+v} S_X
     \ge \frac{e^{-2(6\beta+2)}}{2N}\Pr\{|H_{2,0}|\le1\}.
$$
这个概率随 $t,u\downarrow0$ 一致于 $L$ 趋于一。由 $F_2'(0)=0$ 积分得第一条。磁化率有限时 $M_\beta(h)\le h\chi(\beta)/N$，所以第二条成立。

在磁化率发散时，亦可不使用未知的 $M_\beta(h)$ 而选取 (4) 的一列小场。固定 $p>4/3$，由[场的积分下界](field.md)有
$\int_0^1(\sqrt h/M_\beta(h))^p\,dh/h<\infty$。取 $t=\log^{-a}(1/h)$，$0<a<2/(3p)$，则沿一列 $h\downarrow0$ 有 $h/(M_\beta(h)^2t^3)\to0$，否则上述积分发散。均方结论在这一列成立。

若 $\beta_*<\beta_{\rm ord}$，可在 $\beta=\beta_*$ 同时使用 (1)、(4)，且所有真正出现的温度均在无自发磁化的区间内。要推出阈值相等，足以证明严格低于 $\beta_{\rm ord}$ 的任一无磁化温度不能出现 $R_2(h)/R_1(h)\to0$。虽然两种场都有独立的格点高斯部分，第二种场还含有与自旋信号相联系的格边漂移，且其梯度噪声可大于格点噪声。这里尚未取得两种响应的下比较。
