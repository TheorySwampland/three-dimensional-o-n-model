# 先把一窗两点腿的三荷反射到轴上

**研究推导，待复核。** 在[首交后的轴向比较](axis.md)中改为同时对两种荷作双角比较。固定有限 $N\ge3$，三维零场最近邻铁磁单位球面，仍取[偶周期磁化率端点](../../continuity/endpoint.md)的周期极限态，沿用[首交三荷](growth.md)的全套记号。以下不用 W。

## 结论

有
$$
                     \boxed{\quad 25x\le49p-12 .\quad}              \tag{1}
$$
特别 $x=2$ 时 $p\ge62/49$。取 $0<\delta<x$，在 $X_R/R^\delta$ 的二进历史纪录上有
$$
 X_R\lesssim_\delta 1+R^3 B_R+
     R^3 B_R^{19/20}A^{-1/2}
          \sum_{\substack{l\le R\\l\ {\rm 二进}}}
                l^3(l/R)^{1/10} B_l^{3/2}.                        \tag{2}
$$
这里 $p=\limsup\log_R(R^3 b_R)$，$x=\limsup\log_R X_R$，$A^2=X_R/R^3$，$B_l=\max_{h\le l}(h/l)^2 b_h$。

## 轴点附加一对窗腿

取 $1\le d\le C R$，写 $L=B_{d\wedge R}$，$B=B_R$，$g_d=G(0,d e_1)$。在上述纪录有
$$
                     g_d\gtrsim_C(R/d)A^2 .                       \tag{3}
$$
对 $d\le cR$ 用[纪录给的小轴距下界](axis.md#给后段的九阶矩选轴距)。又 $g_{cR/2}\lesssim_c A^2$，由[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)即得。故轴向对数凸性将下界延至 $CR$。

取沿坐标轴相距 $d$ 的 $i,j$，位于 $Q_{CR}$。令 $W$ 为[共同角图](growth.md#保留三荷的共同角图)中覆盖所需位置的均匀大窗，容许把固定盒径及高度常数放大。记
$$
       K_n=\langle z_i^n\bar z_j^n\rangle,\quad
       T_n=\langle z_i^n\bar z_j^n |z_W|^2\rangle,\quad
       H_n(i,j)=\langle z_i^n\bar z_j^{n-1}\bar z_W\rangle .
$$
有
$$
       K_2=b_d^2\lesssim L^2,\quad K_3\lesssim K_2^2/g_d,\qquad
       T_2\lesssim L^2,\quad T_3\lesssim L^4/g_d.                  \tag{4}
$$
首行前两项用轴向不增和[钉点同号源](../reconnect/pin.md#钉点后的同号源)。由[内窗混合三点](../replica/collar.md#不在内尺度要求纪录)，$H_2(i,j)\lesssim A L$。以 $j$ 为共同背景腿在 $i$ 钉点，
$$
              H_3(i,j)\lesssim (K_2/g_d) A L .
$$
交换 $i,j$ 同理。对 $n=1,2,3$ 以 $(n-1)$ 枚 $+i,-j$ 对为背景，另加四标签 $+i,-j,+W,-W$，用[根式交换 (1)](../../large-charge/labelexchange.md#三角不等式)得
$$
        K_{n-1} T_n
           \le 2 K_n T_{n-1}+2H_n(i,j)H_n(j,i).
$$
对两枚窗腿先按位置取该式再求和。$K_0=1$，$T_0\lesssim1$，$H_1\lesssim A$，故 $T_1\lesssim g_d$。再用 $g_d\gtrsim A^2$ 得 $T_2\lesssim L^2$ 和
$$
        T_3\lesssim (K_2/g_d)L^2+ K_2 A^2 L^2/g_d^2
                  \lesssim L^4/g_d .
$$
$K_2>0$，不要求它与 $L^2$ 可比。

## 非轴的三处位置

取首交位置 $k$、共同终点 $y$，$d=|k-y|_\infty\ge1$。对任意同型非负窗 $W$，有
$$
      \langle z_k^3\bar z_y^2\bar z_W\rangle
                                 \lesssim L^3/\sqrt{g_d}.           \tag{5}
$$
在距离最大的坐标方向过 $k,y$ 中点作反射。将 $W$ 分到面两侧，面上权任择一侧。对跟 $k$ 同侧的部分，反射 Cauchy 上界为 $\sqrt{T_3 K_2}$。这里 $T_3$ 的两枚窗腿实际互为反射，先用角矩非负以共同大窗覆盖即可。跟 $y$ 同侧的部分同理为 $\sqrt{K_3 T_2}$。应用 (4) 时各轴点对分别取 $k$ 和它的镜像、$y$ 和它的镜像，均相距 $d$。两项合并给 (5)，没有用非轴磁核下界。

在 $k$ 钉点，保持共同的一根 $W$，再添一根 $W$ 的代价至多为 $C B/A$。故
$$
        \langle z_k^4\bar z_y^2\bar z_W^2\rangle
                   \lesssim (B/A) L^3/\sqrt{g_d}
                   \lesssim B L^3 A^{-2}(d/R)^{1/2}.               \tag{6}
$$

## 两份不同荷同时比较

在有限图上给定第一平面平方振幅 $a$，写
$$
       Z=\widehat{z_k^3\bar z_W^2\bar z_y},\quad
       g=\widehat{z_k\bar z_y},\quad
       H=\widehat{z_k^2\bar z_W^2},\quad
       J=\widehat{z_k^4\bar z_y^2\bar z_W^2}.
$$
帽号为给定 $a$ 的实际角图。对 $Z,g$ 用[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)，两根窗腿按位置开根求和再用 Cauchy 得
$$
                 Z^2 g^2\le J H .
$$
差荷中的同点模平方因子至多一。又
$$
              \mathbb E_a H^4\lesssim B^3/A^2
$$
于热力学上极限。确实两份 $H$ 的和差荷给
$H^4\le\widehat{z_k^4\bar z_W^4}\,\widehat{|z_W|^4}$。
如[首交三荷四阶的证明](growth.md#保留三荷的共同角图)，用 Ginibre 合成一份，再对两枚正窗腿各与真空抽对，每对只付 $O(1)$，剩余纯四荷按钉点比较上控即可。

于是由 [首交三荷 (4)](growth.md#保留三荷的共同角图) 及 (6)，
$$
 \begin{aligned}
 \mathbb E_a[Zg]
   &\le \mathbb E_a[Z^{3/5}g^{3/5}J^{1/5}H^{1/5}]\\
   &\le(\mathbb E_a Z)^{3/5}(\mathbb E_a g^4)^{3/20}
              (\mathbb E_a J)^{1/5}(\mathbb E_a H^4)^{1/20}\\
   &\lesssim B^{19/20} L^{3/2} A^{-1/2}(d/R)^{1/10}.
 \end{aligned}
$$
按[首次相交](growth.md#逐对取第一次相交)求和即得 (2)。因 $p\ge1$，代入 $B_l\lesssim_\eta l^{p-3+\eta}$ 后，距离幂 $3+1/10+3(p-3+\eta)/2$ 严格为正。按[纪录子列](axis.md#指数)取到上指数 $x$，若 $x>p$ 得
$$
             x\le 6+\tfrac{49}{20}(p-3)+(3-x)/4 ,
$$
即 (1)。$x=p$ 时直接成立。所得指数仍不足以由 $x=2$ 保证可积二荷纪录。

## 再交换一次，保留两枚分离的同号腿

将 $H^4$ 的估计换成两个不同位置的比较可再省一项，得到
$$
        \boxed{\qquad 11x\le22p-6,\qquad
                     x=2\ \Longrightarrow\ p\ge14/11 .\qquad}       \tag{7}
$$
在 (2) 的同一纪录上，右侧末项相应换成
$$
       R^3 B_R^{17/18}A^{-4/9}
          \sum_{\substack{l\le R\\l\ {\rm 二进}}}
                       l^3(l/R)^{1/9}B_l^{3/2}.                    \tag{8}
$$

确实，令 $U=\widehat{z_k z_y\bar z_W^2}$。再一次条件双角比较给
$$
                 g^2 H^2\le Z U,\qquad
                 U^4\le \widehat{z_k^2 z_y^2\bar z_W^4}
                                            \,\widehat{|z_W|^4}.
$$
后一式同样用 Ginibre 合入一表后抽去两对窗腿。由[同号源的稳定性](../arrival/planes.md#两条桥的一访上界)，
$$
        \mathbb E_a U^4\lesssim\langle z_k^2 z_y^2\bar z_W^4\rangle
             \lesssim \langle z_k^2\bar z_W^2\rangle
                       \langle z_y^2\bar z_W^2\rangle
             \lesssim B^2 .
$$
把 $Z^2 g^2\le JH$ 平方，再代 $g^2 H^2\le ZU$，即 $Z^3 g^6\le J^2 U$。若 $Z=0$，此式也成立。于是
$$
 \begin{aligned}
  \mathbb E_a[Zg]
     &\le (\mathbb E_a Z)^{2/3}(\mathbb E_a g^4)^{1/12}
                      (\mathbb E_a J)^{2/9}(\mathbb E_a U^4)^{1/36}\\
     &\lesssim B^{17/18} L^{3/2} A^{-4/9}(d/R)^{1/9}.
 \end{aligned}
$$
求和得 (8)，距离幂仍严格为正。最后 $x>p$ 时
$x\le6+22(p-3)/9+2(3-x)/9$，化简得 (7)。在 $x\le2$ 的范围，(7) 比 (1) 给出更高的 $p$ 下界。
