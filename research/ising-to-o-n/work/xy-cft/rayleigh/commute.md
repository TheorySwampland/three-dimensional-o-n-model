# 真面 Casimir 差中只留一次明确的传感器微分

**固定共形聚点上的推导，待复核。** 使用[两面法向热流](../modulus/seam.md)、[共形生成元的约定](../modulus/casimir.md#记号和结论)和[平滑换表](switch.md)。把[真面公式 (5)](../modulus/seam.md#同时改变两份条件律)中两张面同时改变的二阶项改写为一次项。所得每个配对都含一次显式的字母微分，而且若只有一侧读数则逐项消去。用于大盒得分时，这给出内盒部分的逐根定位。式 (8) 中保留了一次远距损失。

## 三个方向的记号

真面取 $x_3=0$，$Z(0,t)$ 为能量三标量初级点，$t>0$，$\psi=\Pi Z(0,t)$，$\Pi$ 为给定真面芽的投影。用正侧和负侧各一个光滑局部读数 $F,G$，记 $f=\Pi F$、$g=\Pi G$。两侧严格离面。所有下式对有限多个 $FG$ 的和按线性读取。面内生成元记为 $U$，可取 $P_\alpha,K_\alpha,D,M_{12}$，$\alpha=1,2$。面法向取
$$
          A=P_3,\qquad B_\alpha=M_{\alpha3},\qquad R=-K_3 .
$$
以下 $R$ 只表示生成元。在面上速度分别是 $1,x_\alpha,|x|^2$ 倍的法向单位。对它们的任意线性组合 $V$，令 $L_V$ 表在正侧的面生成元，沿用[法向公式 (2)](../modulus/seam.md#法向生成元)的右导数符号。因此
$$
         L_V f=\Pi(VF),\qquad L_V g=-\Pi(VG) .                     \tag{1}
$$
对非负速度可用实际半群，不定号的式子只按线性组合计算。$L_V\psi$ 也按正侧取。与之相反，$U$ 在两侧都按原号通过 $\Pi$。

记 $\sum_V w_V$ 为[式 (1) 的平方分解](../modulus/seam.md#法向生成元)中按各法向速度及其权求和，即
$$
     \sum_V w_V V\otimes V
            =\tfrac12(A\otimes R+R\otimes A)
                                   -\sum_\alpha B_\alpha\otimes B_\alpha .
                                                                    \tag{2}
$$
定义实三线性配对
$$
 Q_V(z;f,g)=E[(L_V z)fg-z(L_V f)g-zf(L_V g)] .
$$
在非负速度上，它恰为
$\left.\partial_s\right|_{0+}E[z(X)(f(X')-f(X))(g(X')-g(X))]$，$X'$ 为相邻的移动面。只要把第一项按自伴性移到 $z$ 即得。特别 $f=1$ 或 $g=1$ 时为零，包括把 $z$ 换成 $L_V z$ 的情形。记
$$
            E(V,U)=Q_V(\psi;Uf,g)+Q_V(\psi;f,Ug) .
$$
本页 $E(V,U)$ 的两个位置总是法向、面内的生成元，$E[\cdot]$ 才表示期望。

## 一次混合差

有
$$
 \begin{aligned}
 E[\psi\,\Pi C(FG)]
    ={}&-\sum_V w_V\big[
       Q_V(\psi;L_V f,g)+Q_V(\psi;f,L_V g)\big]-\mathcal J \\
       &-4\sum_V w_V E[\psi(L_V f)(L_V g)],\\
  \mathcal J={}&\sum_V w_V Q_V(L_V\psi;f,g) .
 \end{aligned}                                                      \tag{3}
$$
确实按定义将每个 $V$ 的三个 $Q_V$ 的负和展开，混合项系数为 $+2$。还要加上式中系数 $-4$ 的一项，合得
$$
        -E[(L_V^2\psi)fg]+
           E[\psi((L_V^2f)g+f(L_V^2g)-2(L_Vf)(L_Vg))].
$$
按权相加即[真面公式 (4)](../modulus/seam.md#同时改变两份条件律)。至此第一行已各有一枚显式的传感器微分，$\mathcal J$ 尚无。

对面内生成元 $U$，有
$$
          Q_V(U\psi;f,g)+E(V,U)=Q_{[V,U]}(\psi;f,g).               \tag{4}
$$
因为 $U$ 在真面乘积上服从 Leibniz 公式，且整个乘积的 $U$ 微分均值为零。将 $U$ 通过三个 $L_V$ 分别留下同一个交换子。$[L_V,U]=L_{[V,U]}$ 在上述三类向量上直接由 (1) 及面内运动保持两侧得到。各式可先在光滑严格内支磁窗上计算，点态用正侧球面代表并取有缓冲的强导数。没有对两枚预测的乘积取法向生成元。

## 去掉未微分的传感器

只在这一节以 $F_V(z)=Q_V(z;f,g)$ 简写。点位为 $(0,0,t)$，故按共形主场律有
$$
 \begin{gathered}
 L_A\psi=\partial_t\psi,\quad D\psi=t\partial_t\psi+3\psi,
       \quad L_R\psi=-t^2\partial_t\psi-6t\psi,\\
 L_{B_\alpha}\psi=-tP_\alpha\psi,\qquad
                  (K_\alpha+t^2P_\alpha)\psi=0 .
 \end{gathered}                                                      \tag{5}
$$
用 $[A,D]=-A$、$[R,D]=R$、$[B_\alpha,P_\alpha]=A$ 代入 (4)，得
$$
 \begin{aligned}
    tF_A(\partial_t\psi)&=-4F_A(\psi)-E(A,D),\\
    tF_R(\partial_t\psi)&=-2F_R(\psi)-E(R,D),\\
         F_{B_\alpha}(P_\alpha\psi)&=F_A(\psi)-E(B_\alpha,P_\alpha).
 \end{aligned}
$$
另因 $[B_\alpha,K_\alpha]=-R$，对 (5) 末式使用 (4) 得
$$
     t^2 F_A(\psi)-F_R(\psi)
                   =E(B_\alpha,K_\alpha)+t^2 E(B_\alpha,P_\alpha)
$$
对两个 $\alpha$ 分别成立。对二式取平均，代入 (2)、(3)，得到
$$
 \boxed{\quad
    2t\mathcal J
           =t^2\left[E(A,D)-\sum_\alpha E(B_\alpha,P_\alpha)\right]
                +\sum_\alpha E(B_\alpha,K_\alpha)-E(R,D).
       \quad}                                                       \tag{6}
$$
这不要求传感器或测试本身关于真面上的旋转不变。

同式在单位球面、插入球心时更短。取 $f$ 来自内侧，$g$ 来自外侧，$L_V$ 在内侧按正号。置
$$
         W_i=P_i+K_i,\qquad V_i=P_i-K_i,\qquad 1\le i\le3 .
$$
$W_i$ 在球面上是法向，$V_i$ 切向。法向平方部分为 $D^2-\tfrac14\sum_i W_i^2$。由球反演对合及球面分隔，(1)、(3)、(4) 在该记号下仍成立。也可把球心到平面上方一点的共形换图用于全部等式。$D\psi=3\psi$，$V_i\psi=L_{W_i}\psi$，$[W_i,V_i]=4D$。从而
$$
             \boxed{\qquad\mathcal J=\tfrac14\sum_{i=1}^3
                                   E(W_i,V_i).\qquad}              \tag{7}
$$
这里用 $Q_D(3\psi;f,g)=3Q_D(\psi;f,g)$ 抵消三个 $4Q_D/4$。$L_D$ 的正号对应球内伸缩的原始生成元，对向内的收缩半群则须改号。

## 只读根改写

取 $S$ 为有限两半表的任意联合函数。对式 (3)、(6)、(7) 作乘积分配时，形如 $Q_V(\psi;Uf,g)+Q_V(\psi;f,Ug)$ 的项可先把面内微分 $U$ 分配到格位 $i$。以 $i$ 在正侧为例，乘积中的该位改为
$$
                (U T_{i,c})\,\mathcal U(\nabla_{i,c} S)
$$
并对字母 $c$ 求和。再代入 $Q_V$，后者的法向微分按照该项的物理侧别按正负号继续求导。式 (3) 中用 $L_V$ 的两个位置也作相同分配，负侧第一次微分另付负号。附加的 $-4$ 项是[两面公式 (5) 的第二行](../modulus/seam.md#第二行只读跨面的两位混差)的两倍，直接取正负侧各一次微分，对应两枚字母混差。若把它也分配到首次微分位，可在两个顺序各计一半。每个分出的 $i,c$ 项若 $\nabla_{i,c}S$ 不读另一侧，就严格为零。这里用的是 $Q_V$ 消去单侧，先固定实际受第一次微分的格位，再考察其余字母。只要替换 $\nabla_{i,c}S$，误差按[光滑条件平均及其导数](../interior/switch.md#光滑读数的矩)只付支撑、位置及 $1+t+t^{-1}$ 的固定幂，允许把输入 $L^p$ 略降到某个 $L^s$，$1<s<p$。具体地，$Q_V$ 的三个期望都是在同一真面条件下的两侧乘积。合并两侧后就是一份实部联合读数与 $\psi$ 或 $L_V\psi$ 配对，原根至多指定一个字母。微分仅落在光滑报告的概率上。

因此对[平滑表的盒得分](switch.md#同一份真磁场上的四种读数) $S_m$，在距盒心不超过 $m/3$ 的首次微分位，都可将 $\nabla_{i,c} S_m$ 换成 $\tau_i h_c$ 至指数误差，先比较以 $i$ 为心的共同大盒与内盒。$h_c$ 分成半宽 $r$ 的局部层后，距面大于 $r+1$ 的位在本层无贡献。给定一个切向位置，所有需要求和的法向位至多 $C(1+r)$ 个，对 $r$ 仍有指数局部尾。若一侧的整个传感器缺失，可把所有实际读位隔开的情形直接略去。这里没有对大盒最外部的第一微分位使用根的内盒逼近。

## 切向移心

说明式 (6) 的实际位置幂。记 $x=(x_1,x_2)$ 为一条切向列的位置，把传感器平移回该列为零，点态相应在 $(-x,t)$。写 $B_x=\sum_\alpha x_\alpha B_\alpha$，$P_x,K_x$ 同理。置
$$
      U_0=A\otimes D-\sum_\alpha B_\alpha\otimes P_\alpha,\qquad
      U_2=\sum_\alpha B_\alpha\otimes K_\alpha-R\otimes D .
$$
将生成元的速度多项式在局部坐标加 $x$ 处展开，右边 $t^2 U_0+U_2$ 恰变为
$$
 \boxed{\quad
      (t^2+|x|^2) U_0 + U_2 +
           A\otimes K_x - R\otimes P_x
             +2\sum_{\alpha,\beta}x_\beta B_\alpha\otimes M_{\alpha\beta}.
       \quad}                                                       \tag{8}
$$
确实 $B_\alpha$ 换为 $B_\alpha+x_\alpha A$，$R$ 换为 $R+2B_x+|x|^2 A$，$D$ 换为 $D+P_x$，
$$
    K_\alpha\longmapsto K_\alpha+2x_\alpha D+
              2\sum_\beta x_\beta M_{\alpha\beta}
                     +2x_\alpha P_x-|x|^2P_\alpha .
$$
代入逐项消去三次及非标量二次系数。$U_0$ 本身保持不变。式 (3) 的第一行使用的法向双线性张量 (2) 也保持不变。因为 (8) 只是对两槽生成元作代数展开，逐首次微分位使用也成立。

式 (8) 除以 $2t$ 后留下 $(t^2+|x|^2)/(2t)$ 倍的 $U_0$。若仅对每个局部物理项分别使用[中面反演的有隙上盖](../pruning/return.md#外测)，这个系数在 $|x|\asymp t$ 处损失一幂 $t$。该上盖原来还需高于二的指定矩。因此此处的代数局部化尚未单独推出维三漂移为零。
