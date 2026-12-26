# 两条随机轮廓经过同一真键时必须出现的相位放大

研究推导，待复核。三维最近邻零场 XY。续[奇数通量的 Fourier 测试](odd.md)。这次取**未改强度的实心盒**。把一张切面上的穿边排成一列，每次在前面的键上放相位 $\pi$，再沿当前位置将相位从零移到 $\pi$。对不同切面和次序先平均，后在给定合计无向重数下取条件期望。其平方范数中只有两个相位的联合代价，以及在同一个有符号背景下单独移动一条键的二点差。以下导出假设温带中这两项必须满足的定量限制。

## 图与相位

假设 $\beta_\chi<\beta_c$，在该区间内取几乎每个 $\beta$。记 $g(r)$ 为全格轴上点积。取充分大的固定整数 $A$，二进 $R$，$L=\log(2R)$。取未改强度自由盒 $\Lambda=Q_{A R}$，$x=0,\ y=4Re_1$，$q=x-y$。在一列正下密度尺度上
$$
          c(q)=G_\Lambda(x,y)\asymp g(R),\quad
          g(R)\le C R^{-p},\qquad
          \sum_{e\subset\Lambda}J_e\partial_{J_e}\log c(q)
                                                       \le C_\beta L^3 ,
                                                                    \tag{1}
$$
其中 $1<p<3/2$。前两项见[开迹首达前沿的选面](../fidelity/front.md#选中的面)、[严格幂](../xy/endpoint.md#结论)与[缩到固定倍盒](weight.md#结论)。具体地，取 $g(R)\le C g(4R)$ 的尺度，再以固定大 $A$ 使六个触侧面的损失和至多 $g(4R)/2$。最后一项由[温度积分](../fidelity/matching.md#一道薄层)即可，未改强度时对数点积的幂次下界也可直接用[强段 (5)](onset.md#每次把子层数加倍)。

每条真键定参考方向一次。对于物理 Taylor 流净数 $I$，写
$$
       \phi_a(t)=\mathbb E_a e^{\mathrm i t\cdot I},\qquad
        F(t)=\Re\frac{\phi_q(t)}{\phi_0(t)},\qquad
        K(t,u)=\frac{\phi_0(t-u)\phi_0(t+u)}
                       {\phi_0(t)^2\phi_0(u)^2}.
$$
这里 $\phi_0$ 严格正，$F(t)$ 是同一盒中在键上加入实相位 $t$ 后的 $x,y$ 点积除以 $c(q)$。有 $|F(t)|\le1$，见[相位扰动的正性](../erosion/phase.md#两列定向和共同记录)，允许先加梯度以调整有源复相位。$K(t,u)$ 只涉及真空。

## 经过同一键的两个次序

随机取把 $x$ 与 $y$ 分开的有向切面 $\mathcal S$，并将穿边集 $E(\mathcal S)$ 排序，分布不依赖物理流。每个穿边由 $x$ 所在侧指向另一侧，$\chi_e=\pm1$ 表示这与参考方向同或反。令
$$
      t_e(v)=\pi\sum_{\substack{f\in E(\mathcal S)\\f\text{ 先于 }e}}
                 \chi_f \mathbf1_f+v\chi_e\mathbf1_e
                  \qquad (0\le v\le\pi).
$$
独立取第二份 $\mathcal S'$，相应记作 $\chi'_e,u_e(w)$。在 $e$ 共同入选时下式中的 $t=t_e(v),u=u_e(w)$ 满足 $t-u$ 与 $t+u$ 在 $e$ 以外完全相同模 $2\pi$，且仅有 $0,\pi$ 两种值。于是 $F(t-u)-F(t+u)$ 只涉及**单独一条真键**两次取不同角。

对上述任意切面分布，在 (1) 的尺度上有
$$
 \boxed{\quad
  \mathbb E_{\mathcal S,\mathcal S'}\sum_{e\in E(\mathcal S)\cap E(\mathcal S')}
      \chi_e\chi'_e
       \int_0^\pi\!\!\int_0^\pi
                K(t,u)[F(t-u)-F(t+u)]\,dv\,dw
                                   \ \ge\ c_\beta L^{-5}.
       \quad}                                                        \tag{2}
$$
特别允许把左侧被积量换成绝对值。为证取[两列净数及极化导数 (5)](odd.md#从第二列预测第一列)的 $\sigma,\xi,m_e,k$。给定切面，把 $F(0)=1$ 与整面翻转值 $-1$ 的差沿所取次序分开，则
$$
       1=\sum_e \mathbb E[\sigma_e\, T_e(\xi)],\qquad
       T_e(\xi)=\mathbb E_{\mathcal S}
           \frac{\chi_e\mathbf1_{\{e\in E(\mathcal S)\}}}{2}
                 \int_0^\pi\frac{\sin(t_e(v)\cdot\xi)}
                                    {\phi_0(t_e(v))^2}\,dv .
$$
未入选时整项置零。置 $U_e(k)=\mathbb E[T_e(\xi)\mid k]$。给定 $k$ 两列同律独立，故 $1=\sum_e\mathbb E m_e U_e$。由 (1)、单键指数尾和[单键平方公式](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，
$$
               \sum_e\mathbb E m_e^2\le C_\beta L^5 .
$$
在 $k_e\le L^2$ 上用平方公式，在其余部分用 $m_e^2\le k_e^2$。两份流的单键指数矩由将单键增至固定倍的配分比控制，至多多付一个 $1/c(q)$，故尾项连同键数仍低于任意负幂。

由 Cauchy，$\sum_e\mathbb E U_e^2\ge c_\beta L^{-5}$。这里不能将 $U_e$ 的平方改用未取条件期望的 $T_e$ 的平方来获得下列相位组合。对同一 $k$ 使用两列，展开正弦乘积有
$$
   2\mathbb E\sin(t\cdot\sigma)\sin(u\cdot\xi)
                =\phi_0(t-u)\phi_0(t+u)[F(t-u)-F(t+u)] ,
$$
见[归一极化](../interface/twist.md#归一化的极化)。所以 $8\sum_e\mathbb E U_e^2$ 恰为 (2) 的左侧。

## 足够的上界

可要求每份切面的穿边至多 $C R^2$，任一给定真键入选概率至多 $C/R$，全部穿边与 $x,y$ 均至少相距 $R/2$。[下一页的随机切面](contact.md)还有经过共同键的两条轮廓的几何估计。因为期望共同穿边数至多 $CR$，以下两个尚待证明的估计如能同时成立就足够排除温带。

* 对上述测试中的有符号背景，在 $e$ 上改变相位时
$$
              |F(t-u)-F(t+u)|\le C g(R).
$$
* 两个独立次序的真空比值满足
$$
   \mathbb E\sum_{e\in E(\mathcal S)\cap E(\mathcal S')}
       \int_0^\pi\!\!\int_0^\pi K(t,u)\,dv\,dw
                               \le C_\epsilon R^{1+\epsilon}
                  \qquad (0<\epsilon<p-1).
$$

第一条在没有其它相位时有下节的证明。一般有符号背景的归一配分比可能很小，未从普通四腿界推出这一条。

## 只改一条相位

取原图中一条键 $e=ij$，令 $P=x-y$，$Q=n(i-j)$。对 $n\ge1$，
$$
   |c(P+Q)-c(P)c(Q)|
             \le C n^2 \max_{a\in\{x,y\},\ d\in\{i,j\}} G(a,d)^2 .
$$
对上界从单个 $x$ 与零荷图交换，若开迹到 $y$ 则给出乘积，若到某个 $j$，则得到 $G(x,j)c(n i-(n-1)j-y)$。对最后这一因子再从 $y$ 出发作反向的相同交换，至多 $nG(i,y)$，故右侧常数可取 $n^2$ 作为次数费用。$P-Q$ 同理，二者的平均由 Ginibre 控制给出下界。$n<0$ 时交换两端。

删去 $e$ 后使用此式，再将 $e$ 按带相位的 Bessel 级数加回。分子减去未加回时点积乘分母的绝对值至多
$C\sum_n (1+|n|)^2 I_n(J_e)g(R)^2\le C'g(R)^2$。因为删除只会降低普通点积，且分母是单键配分比，至少 $e^{-J_e}$。最后除以 $c(q)\asymp g(R)$ 得所需上界。这里仅说明单键相位的基准情形。
