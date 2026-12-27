# 真实圆盘上的两条直臂

研究推导，待复核。沿用[逐尺度熵界](budget.md)的真平面和共同几何平均，取[端点可动的薄带 (2)](joint.md#端点可动的薄带)。半径 $R$ 圆盘记作 $D_R$。定义去掉条带线性项后的直臂
$$
       E_R(u)=S(D_R+[0,u]e_1)-S(D_R)-u s(2R).
$$
长度分别为 $vR,wR$ 的左右两臂超出 $D_R$ 的部分记为 $A,B$。令 $c_R(v,w)$ 为 $A,B$ 给定 $D_R$ 后的量子条件信息之共同平均。本页给出[原单元直臂 (7)](../../../ising-to-o-n/work/xy-cft/selection/contact.md#同一磁聚点的有限臂)在三、四分量真面上的移用，并包含物理网中实际相切的两端。

## 长短尺度

有 $E_R$ 非负递增凹，$E_R(0)=0$。对 $v>0,w>0$，
$$
 \begin{gathered}
       c_R(v,w)=E_R(vR)+E_R(wR)-E_R((v+w)R)
                  \ \uparrow\ E_R(vR) \qquad(w\to\infty),\\
 \boxed{\qquad
    E_R(vR)\ \lesssim\
                 \begin{cases}\sqrt v,&0<v\le1,\\
                      1+\log v,&v\ge1 ,
                  \end{cases}\qquad (R>0).
          \qquad}                                                     \tag{1}
 \end{gathered}
$$
第一行由两管的交并、[首次经过和直臂的末端斜率](../../../ising-to-o-n/work/xy-cft/modular/sweep.md#直臂)取得。后者只用同一真面的平移、强次可加、单点熵界和矩形长率，角端并列在几何平均下是零测。定义
$$
  T_{R,w}=D_R+[-wR,0]e_1,\quad z_\theta=R(\sin\theta,\cos\theta),
 \quad J_w(R,\theta)=2R^2\sin\theta
                   \big[h(D_R,z_\theta)-h(T_{R,w},z_\theta)\big],
$$
$0<\theta<\pi/2$。根增量 $h$ 同[无限角](budget.md#圆盘扇区和无限角)，$J_\infty$ 用单调极限。于是有
$$
 \begin{aligned}
      Y(\log R)&=\int_0^{\pi/2}J_\infty(R,\theta)\,d\theta
                  =R C_{\rm disk}(R),\\
      E_R(vR)&=\int_0^v\!\!\int_0^{\pi/2}
                         (J_\infty-J_w)(R,\theta)\,d\theta\,dw .
 \end{aligned}                                                        \tag{2}
$$
在有限端是直臂沿水平方向推进，端帽法向速度 $\sin\theta$，按上下镜像给二，末端斜率为 $s(2R)$。无穷端只先在固定 $R$ 下用单点熵支配。

对 (1) 的短臂，在左半圆取 $(-\sin\theta,\cos\theta)$，$\theta\in(0,\pi)$，记 $d=\min(1,\theta,\pi-\theta)$。左侧新增区沿该径向的厚度至多 $C R\min(vd,d^2)$。前者用水平延伸的支撑函数，后者用 $|y|\le R$，端部第二式与臂长无关。按[局部框的构造](../../../ising-to-o-n/work/xy-cft/selection/contact.md#一小段上的两片余量)逐段从一端走到另一端。取弧度长 $l\asymp\kappa d$，$\kappa$ 固定充分小，以切线为横向，框大小 $H=2lR$。原盘和全部左管分别为两张图的下方。图的一阶导数 Lipschitz 常数至多 $C/R$，两边高度差至多 $C R\min(vd,d^2)$。对中间段先取 $v\ll\kappa$，端部 $d$ 足够小时任意 $v$ 均可。后一情形因为到水平线段的投影长度至多 $C R d$，法向与端点处法向只差 $O(d)$。

在这一步左肩给定已加入的整管，右肩给定原盘，中央额外给定的部分及测试均可收到厚度比 $h\lesssim_\kappa\min(v,d)$ 的一条带内。另一臂及框外额外条件可并给远端。故[薄带 (2)](joint.md#端点可动的薄带)中取 $\omega(u)=Cdu$、$\delta=\delta_0\min(1,\sqrt{v/d})$，本段平均费用至多
$$
                   C(h/\delta+d\delta)
                        \lesssim\min(d,\sqrt{vd}).
$$
两端按 $d$ 二进档求和，固定 $R$ 时末梢可由面积零极限及单点熵处理，得 $c_R(v,w)\lesssim\sqrt v$ 一致于 $w$。令 $w\to\infty$，再用凹性覆盖至 $v=1$。同法在两侧先各截去 $d<\lambda$ 部分，从余下的两端向相切点依次补回，即得
$$
  0\le c_R(v,w)- I(A_\lambda:B_\lambda\mid D_R)
                                    \lesssim\lambda                  \tag{3}
$$
对任意有限 $v,w$ 统一成立，右端的 $I$ 也按同一平均读取。此处两臂在物理位置的极角上截断。

对长臂的估计，用[矩形端部逐档扩格](../../../ising-to-o-n/work/xy-cft/armmotion/reach.md#纵向增量)。同宽矩形向长方向增加 $u$ 后，熵超出 $u$ 乘条带率的增量，等于测试段对另一端给定原矩形后的条件信息极限。原长不小于宽 $a$ 时，可先将测试段扩到长 $8a$ 的整段，再每次将已知最外端向上下各加宽，按 $a,2a,\dots$ 逐档推至 $u$，每档固定格数。每排首格给定横向整行，其余格只用一格阶梯，故按[逐尺度界 (7)](budget.md#每个尺度上的费用)总增量至多 $C(1+\log^+(u/a))$。由[同高外包](../../../ising-to-o-n/work/xy-cft/secant/extension.md#同高的两个图形)，已伸出 $2R$ 后的 $E_R$ 增量被宽 $2R$ 的该矩形增量上盖。若 $2R<1$，可用同一扩格，直到格长一以前逐档以单点熵乘平均格点数付 $O((2^j a)^2)$，首段也只付 $O(a^2)$。费用仍一致。以上及凹性即为 (1) 第二种范围。


## 相切的物理端

对任一活动磁聚点 $P$ 实现列 $n\to\infty$，有非负递增凹的 $e_P$，$e_P(0)=0$，使对 $v,w\ge0$，
$$
 \boxed{\begin{aligned}
  E_n(nv)&\longrightarrow e_P(v),\\
  c_n(v,w)&\longrightarrow c_P(v,w)= e_P(v)+e_P(w)-e_P(v+w)
                       =\delta_{D_1}(A:B).
 \end{aligned}}                                                       \tag{4}
$$
末项的左右两臂在物理半径一取，$\delta$ 用[单侧有限矩阵定义](joint.md#精确对偶和接触项)。极限对有限臂长紧区间一致，对 $(P,v,w)$ 联合连续。

先取 $v,w>0$、固定 $\lambda>0$，在盘的中间直径删去细缝 $|x|<h$。对截断的两侧用[正距增量 (7)](joint.md#精确对偶和接触项)。此时两个测试与直径相距至少 $\sin\lambda$。各个普通信息的拼合端由有限圆弧和直边组成，圆盘外的径向截线与管的边界仍横截，因外法向在该径向上投影正。故得截断版的唯一物理极限。由 (3) 送 $\lambda$，得到 $c_P(v,w)$。物理上两臂向相切点扩大，条件信息只增，故物理全臂不低于该极限。反向只须盘的[精确对偶 (6)](joint.md#精确对偶和接触项)，依[单侧增量的上盖 (3)](../../../ising-to-o-n/work/xy-cft/cofinal/conditional.md#有隙条件信息)在原格实现相应有限输出，正项取紧内下界，负项用盘上压缩弱上界，得到完整的等号。全臂的端点处没有先作开闭对偶假设。

因 (1) 及凹性，
$$
       0\le E_n(nv)-c_n(v,w)
                   \le (v/w) E_n(nw)\lesssim (v/w)(1+\log w)
                          \qquad(w\ge1).
$$
送 $w$ 即得第一式。短臂上盖及凹性给原格和极限的共同模量，如
$|E_R(Rv)-E_R(Rw)|\le E_R(R|v-w|)$。因此 (4) 对有限紧段一致。沿磁律收敛列逐项在各自格距中取足够晚的对角即得联合连续。若 $r_n\to r>0$，由[磁场的实际换元](../track/orbit.md#聚点与磁核)和 (4) 有
$$
                    E_{nr_n}(n u)\to e_{S_{\log r}P}(u/r).
$$
相应 $c$ 的两臂均换作此长度即可。特别 (4) 可在不更换物理网的情形下读任意固定正半径，按[规范酉](rotation.md#内在的正旋转与伸缩)交织即可。这里未得到 $e'_P(0+)$ 的有限性。
