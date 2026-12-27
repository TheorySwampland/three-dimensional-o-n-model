# 沿任意形式弧从解析磁表读出实际漂移的首项

**研究推导，待复核。** 固定三维临界自由 XY 的一份磁聚点 $P$。用[中心一步](../taylor/center.md)、[中央空格](../taylor/metric.md)、[形式驻定恢复](../leaf/formal.md)和[全阶字母恢复](../leaf/return.md)所用的规则。下面的逐弧等式只需单点，应用到真实轨道时取无非磁三次正底的片。取[有限二面群](../analytic/anchor.md#选择有限内部群)和立方群，使实三次层 $E$ 恰为对称磁三次层，$r=\dim E>0$。先选固定大三幂 $B$ 作表的倍率，再选充分大的 $b=B^d$ 作字母倍率，[两种倍率可以兼容](../leaf/formal.md#磁表倍率可以先固定)。固定 $\ell=\log b$。

## 用柱归一磁响应

$V_u$ 是[磁表插入](../analytic/insertion.md)，$D_*$ 为[三次带矩阵](../analytic/visit.md#只读基点的任意阶必要条件)，都按同一模板的列。固定 $r$ 个柱 $X_i$，使 $A z=(D_z X_i)_i$ 在 $E$ 上可逆，见[中心图的一次项](../taylor/center.md#两份形式图)。以下记
$$
     x(Z)=(q^\#_Z X_i)_i,\quad x_*=x(Z(P)),\qquad
     J_x(Z)u=Dx(Z)V_u(Z),\qquad
     W(Z)=V_{J_x(Z)^{-1}\,\cdot\,}(Z).
$$
这里用[局部全纯字母读数](../leaf/report.md#全纯整盒读数与两类相容性)。漂移 $F$ 和归一字母泛函 $\mathcal Q$ 用[同一组柱](../taylor/center.md#用真实柱作坐标)，自变量是相对 $x_*$ 的增量。

在三次带的实基点写 $e_0:\mathbb R^r\to E$ 为模板列同构。则
$$
               J_x(Z(P))=A e_0 .
$$
确实任意 $z\in E$ 给 $t z\bmod t^2$ 上的驻定势，因中心漂移无一次项。由[严格中心代表](../multiplication/quotient.md#驻定根有严格驻定的中心代表)及根梯度单射，在零阶其插入正是 $z$。[整表导数 (5)](../leaf/formal.md#单位距消去局部常数并升一阶)给 $V_{e_0^{-1}z}$，再用[字母辨认 (1)](../leaf/return.md#结论)即得。于是在共同开球内可逆。在一组严格参数间距内，$Dx$ 只需把 $V$ 的输出放到一份预留的弱空间，故 $W$ 保留一次损失的全纯界。

给定任意实或复形式弧 $a(t)\in t\mathbb k[[t]]^r$，取
$$
 \begin{aligned}
       Z_a(0)&=Z(P),&\dot Z_a&=W(Z_a)\dot a,\\
       M(Z)&=J_x(Z)D_*(Z)J_x(Z)^{-1},&
       R_a&=M(Z_a)\dot a .
 \end{aligned}                                                       \tag{1}
$$
这是逐阶唯一的磁表，$x(Z_a)=x_*+a$。每次只把已经取得的系数放入全纯场一次。若 $a$ 收敛，则由[短控制定理](../analytic/flow.md#一次损失的幂级数)整张表也收敛。定义 $R_a$ 时没有假定这条弧驻定，亦没有使用实际漂移的系数。

## 判据

取 $\operatorname{ord}0=\infty$。若 $F(a)$ 的首项为 $c\,t^m$，则
$$
        \boxed{\qquad R_a=-(m/\ell)c\,t^{m-1}+O(t^m).\qquad}       \tag{2}
$$
$F(a)\equiv0$ 时 $R_a\equiv0$，反过来也成立。等价地，漂移与
$$
                         -\ell\int_0^t R_a(s)\,ds
$$
在每条参数弧上同时全零或有完全相同的首项。弧可以任意弯曲。未声称此处的积分只依赖弧的末位。

证明如下。若 $F(a)=0\bmod t^{j+1}$，用 $z=\Phi^{-1}(a)$ 得同阶驻定势 $W_{\rm pot}(z)$，其中 $\Phi,W_{\rm pot}$ 是[形式柱换元和中心势](../taylor/center.md)。相应的磁表 $\widehat Z$ 与字母泛函 $\nu$ 满足
$$
                   x(\widehat Z)=x_*+a,\qquad
                   \nu=\mathcal Q(a)=q^\#_{\widehat Z}
                                          \pmod {t^{j+1}} .
$$
由[驻定表方程](../leaf/formal.md#结论)，$\dot{\widehat Z}=V_w(\widehat Z)$，其中 $w$ 是三次插入的模板坐标。在上式对 $x$ 求导得 $w=J_x(\widehat Z)^{-1}\dot a\bmod t^j$。故 $\widehat Z=Z_a\bmod t^{j+1}$，且 $R_a=0\bmod t^j$。这已处理 $F(a)$ 全零的情形。

现在取 $m<\infty$，$j=m-1\ge1$。在 $\mathbb k[t]/(t^m)$ 上有两项交织
$$
 \begin{aligned}
     K_x(1+DF(a))&=\exp(\ell N_3)K_x,\\
                 N_3&=-e D_*(Z_a)e^{-1}.
 \end{aligned}                                                       \tag{3}
$$
第一项用[先求导再取驻定商 (2)](../taylor/metric.md#先求导再取驻定商)，第二项用[形式三次围道 (3)](../leaf/formal.md#从已知一阶表读取任意一枚三次腿)。这里 $e$ 在该代数内可逆，零阶为 $e_0$。还知道
$$
                     K_x\dot a=e J_x(Z_a)^{-1}\dot a
                                                    \pmod {t^{m-1}} .
                                                                    \tag{4}
$$
确实，$K_x=\mathscr J_3 P_{\rm c}\,DW_{\rm pot}(z)(D\Phi(z))^{-1}$。把它作用于弧速度，就是用 $\mathscr J_3 P_{\rm c}$ 取势弧导数的三次标签。由[中心代表 (2)](../multiplication/quotient.md#驻定根有严格驻定的中心代表)这恰为插入 $e(w)$，因为[实根梯度](../modulus/detect.md)在三次中心无核。求导到这里少一阶，故只取 (4) 的模数。

写 $H=J_x(Z_a)e^{-1}K_x$，则 $H(0)=1$。用 (3) 先乘以速度，得
$$
        H\,\frac d{dt}F(a)
               =\big(\exp(-\ell M(Z_a))-1\big)H\dot a
                                                    \pmod{t^m} .
$$
$M(Z_a)=O(t)$，故 (4) 已足以将最右的 $H\dot a$ 换成 $\dot a$。且 $R_a=O(t^{m-1})$，指数中二次以上的项作用于 $\dot a$ 即为零模 $t^m$。比较 $t^{m-1}$ 得 (2)。这里的负号由 $N_3=-eD_*e^{-1}$ 确定。

## 显式的有限阶判别

给常控制 $u$ 记 $\Psi_P(u)$ 为从 $Z(P)$ 沿 $a(t)=tu$ 到 $t=1$ 的解。于是
$$
     f_P^{\rm rad}(u)=-\ell\int_0^1 M(\Psi_P(su))u\,ds
                                                                    \tag{5}
$$
是 $r$ 个变量的收敛解析芽。在任一条过零直线上，$F$ 与 (5) 的限制有相同首项或同时全零。因而
$$
 \begin{split}
       [F]_k=0 &\ \Longleftrightarrow\ [f_P^{\rm rad}]_k=0,\\
       F_2=\cdots=F_{k-1}=0
          &\ \Longrightarrow\
        F_k(u)=-\frac{\ell}{k}\,[s^{k-1}] M(\Psi_P(su))u .
 \end{split}                                                        \tag{6}
$$
第一式中方括号为总次数不超过 $k$ 的截断，第二式下标为单个齐次项。只须用齐次多项式在全部实方向上的唯一性。对可弯曲的弧应用 (2) 时必须沿**该弧**提升。特别不能用 (6) 宣称 $\operatorname{ord} F(a)=\operatorname{ord} f_P^{\rm rad}(a)$ 对一般弧成立。

例如按[三次带初导数 (7)](../analytic/visit.md#只读基点的任意阶必要条件)，用三次内积升起三点张量的一个指标，得到
$$
              F_2(u)=2\pi\ell\, A\,
                          \mathcal C_P(A^{-1}u,A^{-1}u).
$$
这里 $A z$ 用字母柱读数，不再将磁模板的列基当成正交基。
