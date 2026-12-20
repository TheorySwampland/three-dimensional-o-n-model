# 负四阶量控制全部有限分量数的磁化响应

取[双向压强](pencil.md)的有限图和任意实同轴背景，$N\ge3$。取非负系数 $v_i$，令 $V=Y_v=\sum v_iY_i$、$K=\langle V^2\rangle>0$。也允许该文末节的额外正测量。定义
$$
 P(x)=\langle\cosh(\sqrt x V)\rangle,\qquad
 g(x)=\log P(x),\qquad
 M(t)=\frac{\langle V e^{tV}\rangle}{\langle e^{tV}\rangle}
      =2t g'(t^2).
$$
各式在 $x=0$ 按解析延拓解释。下列结论也包括普通 $XY$，由[平面稳定逼近](../lee/response.md#单点谱表示)直接使用降维后的论证即可。

## 总磁化

对所有 $x\ge0$，
$$
 \boxed{\quad g'(x)>0,\qquad g''(x)\le0,\qquad
                      g'(x)g'''(x)\ge2g''(x)^2.\quad}                  \tag{1}
$$
特别地 $1/g'$ 递增且凹。令 $D=-\kappa_4(V)$，则
$$
 \begin{aligned}
   \kappa_6(V)&\ge\frac{10D^2}{3K},\\
   \frac{Kt}{1+D t^2/(6K)}&\le M(t)\le Kt\qquad(t\ge0),\\
   \frac{3K^2}{D}\log\left(1+\frac{Dt^2}{6K}\right)
             &\le \log\langle e^{tV}\rangle\le\frac{Kt^2}2 .
 \end{aligned}                                                        \tag{2}
$$
若 $D=0$，第三行左侧取连续延拓。对于非零有界 $V$，有 $D>0$，否则第二行与有界性矛盾。这里不使用原图的复配分无零点假设。

**三分量的输入。** 在[降维后的图](localization.md#稳定性适用范围)及其[正测量](pencil.md#可以增添一类正测量)上，$t\mapsto\langle e^{tV}\rangle$ 有实偶多项式逼近，其零点全在虚轴。具体地在 $X,Y$ 的荷变量中置 $p=h+zv,q=h-zv$，得到关于 $z$ 的实稳定多项式，原配分在此线是 $\langle e^{\mathrm i zV}\rangle$ 乘常数。对称近似和各个 $1-\lambda_l\partial_l^2$ 保证 $z$ 反号不变。每个归一多项式在 $z=-\mathrm i\sqrt x$ 的值因而为 $\prod_j(1+u_j x)$，$u_j\ge0$。对数一、二、三阶导分别为 $\sum a_j,-\sum a_j^2,2\sum a_j^3$，其中 $a_j=u_j/(1+u_jx)$。用 Cauchy 再取极限即得 (1) 的非严格不等式。退化的 $V$ 也可使用这两条不等式。

**传回原图。** 逐个固定 $x\ge0$，令 $c=P'(x)/P(x)$。由[高斯观测定位](localization.md#一个球体)可保持一个期望
$$
          P'(x)-cP(x)=0
$$
并使任意另一个指定实线性读数不减或不增。上述差是 $\partial_x\cosh(\sqrt x V)-c\cosh(\sqrt x V)$ 的期望。降维后的分母 $P(x)\ge1$，所以 $c$ 保持。若 $P''-c^2P>0$ 则使这一差不减，在三分量中矛盾。最后一个不等式等价于
$$
       c\frac{P'''}P+c^2\frac{P''}P-2\left(\frac{P''}P\right)^2\ge0 .
$$
这也等价于对任意固定实数 $d$ 都有
$$
              c P'''+(c^2-4d)P''+2d^2P\ge0 .
$$
若有反例，固定相应 $d$，令这一个线性组合在降维时不增，即与三分量输入矛盾。$K>0$ 给 $g'>0$。由于
$$
          g'(0)=K/2,\qquad g''(0)=-D/12,\qquad
                              g'''(0)=\kappa_6(V)/120 ,
$$
由 (1) 及 $1/g'$ 在原点的切线上界得到 (2)，末行直接积分。

## 单点响应

写
$$
 U_i(x)=\left\langle Y_i\frac{\sinh(\sqrt x V)}{\sqrt x}\right\rangle,
 \quad k_i(x)=U_i(x)/P(x),\quad c_i=k_i(0),\quad
 D_i=3c_iK-\langle Y_i V^3\rangle.
$$
则
$$
 \boxed{\qquad k_i(x)\ge0,\qquad k_i'(x)\le0\quad(x\ge0),\qquad
                  D_i\ge\tfrac32 c_i^3.\qquad}                         \tag{3}
$$
特别在零场各向同性时，把 $Y$ 换成任一坐标，对任意非负场形 $v$ 都成立。这也给出低温正磁化态的横向小场响应限制。

**三分量的输入。** 保留全部变量的实稳定逼近 $\mathcal Z(h+a,h-c)$，以 $P_n(z)$ 表示 $a=c=zv$ 后的归一多项式。求 $\partial_{a_i}+\partial_{c_i}$ 的对数导数再作同一代入，得实奇有理函数 $R_i(z)$。对 $v>0$，当 $\operatorname{Im}z>0$ 时其虚部非正，因为每个变量的对数导数都是若干倒数之和，各根的虚部非正。故有限极点全实且简单，留数非负。无穷远的多项式部分至多为 $-a z$，$a\ge0$，因为更高次数会在上半平面内给出两种虚部符号。原点无极点。配对相反实极点后，
$$
               -\frac{R_i(-\mathrm i t)}{-\mathrm i t}
                      =\sum_j\frac{w_j}{1+t^2 u_j},
                 \qquad w_j,u_j\ge0 .
$$
左侧在极限中就是 $k_i(t^2)$。$v$ 有零分量时可先用严格正向量逼近。每个这样的和非负、不增，且在 $x=0$ 以 $w_j$ 作权的 Jensen 下界在极限中给
$$
             k_i(t^2)\ge\frac{c_i}{1+D_i t^2/(6c_i)}
                              \qquad(c_i>0)
$$
于降维后的模型。若 $Y_i$ 另带固定半径 $r_i\ge0$，再把这一个方向导数乘 $r_i$ 即可。用 $t=2/c_i$ 和 $t k_i(t^2)\le1$ 得 $D_i\ge3c_i^3/2$。若 $c_i=0$，由单调性得同一结论。

**传回原图。** $U_i(x)\ge0$ 是线性读数。为证 $k_i'(x)\le0$，保持 $U_i(x)-k_i(x)P(x)$ 的零均值，使 $U_i'(x)-k_i(x)P'(x)$ 不减即可。在此 $k_i(x)$ 先按原图确定并保持为常数。最后保持 $c_i$，则 $D_i$ 也是线性读数，可取不增。故 (3) 全部成立。这一步没有从三分量传回单个 $k_i$ 的完整分式表示。

## 一项应用

若沿一列图或窗口 $D/K^2\to0$，则对任意固定 $s>0$，
$$
             \frac{M(s/\sqrt K)}{s\sqrt K}\to1.
$$
在零场各向同性图上还可把 (2) 的第三行与[两端角度代价](../os/vector/angle.md)联用。在任意两个非负磁窗上，记同一轴向读数为 $A,B$，$K=\langle(A+B)^2\rangle$，$q=\langle AB\rangle>0$，$D=-\kappa_4(A+B)$。设两窗加等强度 $t$ 场时，将一窗转到直角的对数配分损失为 $C(t)$。给出该损失的一个下界时，正交两窗的压强也需要单独的上界，不能从 (1) 擅自按窗口解耦。对于任意现成的上界
$$
          \log\langle e^{tA+tB^\perp}\rangle
                   \le \tfrac{t^2}2(K-2q)+E(t),
$$
直接相减并用 $\log(1+u)\ge u-u^2/2$ 可得
$$
                  C(t)+E(t)\ge q t^2-Dt^4/24.
$$
特别在 $t^2=12q/D$ 时，左侧至少为 $6q^2/D$。这是条件性用法，此处没有断言普通高维球面图有 $E(t)=0$。
