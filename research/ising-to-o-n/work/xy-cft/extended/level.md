# 已见三次轨道在整张真实平面上的双侧分档

**原格研究推导，待复核。** 在[临界可见的轨道](active.md)上工作，$t-s$ 在 $[xL,yL]$，$R=e^t$，$0<x<y$ 固定，$\gamma=\rho/2$。中心可平移，时间法向可取任一格轴。用[完整空间的两孔表示](../cofinal/family.md#一个共同的嵌入)，记 $\Pi$ 为原格时间零面，$P_\Pi$ 为其真角概率，$\mathcal K_\chi$ 为物理荷 $\chi$ 的 Hilbert 空间。以下范数及概率是**实际整面**上的量，允许不能在局部读出的函数。$[h']=h$ 表任一原格整面二阶强代表，取同一超滤。

## 结论

令 $h\in\bigoplus_{\chi\in O}\mathcal K_\chi$。对任何 $\eta>0$，
$$
  \boxed{\quad
      \lim P_\Pi\!\left[
            |h'|^2\mathbf1_{\{|h'|<d^{-\gamma+\eta}
                             \ {\rm 或}\ |h'|>d^{-\gamma-\eta}\}}
              \right]=0 .
          \quad}                                                    \tag{1}
$$
换言之，若 $h\ne0$，可取一份整面角事件 $A$ 使
$$
           P_\Pi(A)=d^{\rho+o(1)},\qquad
          \lim P_\Pi\big[|h'|^2\mathbf1_A\big]=\|h\|^2 .
                                                                    \tag{2}
$$
任何固定有限组向量可共用 (2) 的事件。反之，只要 $P_\Pi(E)\le d^{\rho+b}$，$b>0$ 固定，任取整面角事件 $E$ 都有 $P_\Pi[|h'|^2\mathbf1_E]\to0$。这仍允许相距次幂倍数的多档振幅。

## 在一根严格正底热向量上

取 $\chi\in O$，在时间 $-H$ 处放中心正点，$H$ 为充分大的固定物理数，物理单位 $R$，取对应荷使整面上的热向量在 $\mathcal K_\chi$。按[内部点与平面的槽序](../pairball/mix.md#在任一子事件上只留同一物理荷)可能要用共轭荷，亦属于 $O$。在以该点为心的半宽一壁上，按[单个正底 (4)](active.md#任一单荷及激发)用非负函数 $Y$ 逼近该点的原格预测。置
$$
                        h_0'=E_P[Y\mid\Pi].
$$
则
$$
 \begin{gathered}
   [h_0']=h_0=(2H)^{-3} L_H v_\chi,\qquad
       0\le h_0'\le d^{-\gamma-o(1)},\qquad
                      P_\Pi h_0'\le d^{\gamma-o(1)} .              \tag{3}
 \end{gathered}
$$
确实用原格缩点的正代表 $Z$ 在时间 $-H$ 的同一小壁预测。给定 $\Pi$ 两半空间独立且互为反射，故
$$
             \|E_P[Y-Z\mid\Pi]\|_2^2
                    =P[(Y-Z)\vartheta(Y-Z)]
                              \le C m_R(Y-Z)^2
$$
由两个互离四倍盒同时切出。第一式于是由[热板真空向量 (2)](../fixed/board.md#结论)或[整面纯化](../pairball/purify.md)得到。其余两项是真角条件平均。特别
$$
   P_\Pi\big[(h_0')^2\mathbf1_{\{h_0'<d^{-\gamma+\eta}\}}\big]
                 \le d^{-\gamma+\eta}P_\Pi h_0'\longrightarrow0 ,
$$
上尾按 (3) 直接消失。若用严格不等号相反的边界约定，只须先取小一半的 $\eta$。

## 送到整个物理荷

给正数列 $T$，在原格整面真实二阶超积上取[整面振幅分档](../pulse/packet.md#同一荷上的同一份尾)中 $\mathcal B_{\le T}$，即有共同二阶上盖且逐格 $|u|\le C T$ 的代表的闭线性包。其正交投影 $B_{\le T}$ 压到完整物理空间后在每一荷上是标量。这里无需外层各行已有伸缩不动性。确切地，真实正热步是上确界收缩和自伴收缩，故约化这个闭空间；任何有共同上确界的真实面乘子亦然。其在物理空间的压缩于是同物理热步及角代数对易，按[原格版本的证明](../pairball/reverse.md#传到真实平面的整荷)及[角荷判据](../fixed/cone.md#结论)得标量性。该论证不要求原始投影保持物理空间。

取 $T=d^{-\gamma+\eta}$。由 (3)，对 $|u|\le C T$ 有 $|P_\Pi[h_0' u]|\le C d^{\eta-o(1)}$。所以 $h_0$ 的这个投影为零，压到整荷的标量就是零。反之取 $T=d^{-\gamma-\eta}$，$h_0$ 本身在该闭空间，标量就是一。对任一 $h$ 属于所问荷，两式分别给出
$$
                  B_{\le d^{-\gamma+\eta}}h=0,\qquad
                  B_{\le d^{-\gamma-\eta}}h=h .
$$
第一式中取测试 $u=h'\mathbf1_{\{|h'|\le d^{-\gamma+\eta}\}}$，即得低尾。第二式用 $\eta/2$，以 $C d^{-\gamma-\eta/2}$ 截幅代表在整面二阶中逼近 $h$，得所问上尾。轨道内每条荷的论证都相同，故对全直和成立，证明 (1)。取渐慢的 $\eta\downarrow0$ 即得 (2)，一组有限向量取并即可。小事件的结论用 (1) 的上尾和 $\eta<b/2$ 即得。

## 对半面检验的两个直接推论

* 设 $\mathcal F$ 是任一份原格整面子记录，允许另加共同的私有处理。若有 $\limsup \|E[h'\mid\mathcal F]\|_2>0$，则对任意小的 $\eta>0$，在相应子列上有 $\mathcal F$ 事件 $A$ 满足
$$
    P(A)\le d^{\rho-3\eta},\qquad
                       \liminf P[|h'|^2\mathbf1_A]>0 .             \tag{4}
$$
  确实把 $h'$ 截在 (1) 的 $\eta/4$ 高低界之间，所得 $f$ 的真一阶至多 $C d^{\gamma-\eta/4}$、二阶有界且近似误差趋零。取 $A=\{|E[f\mid\mathcal F]|\ge d^{-\gamma+\eta}\}$，概率由二阶给出。在补集条件预测的二阶平方至多 $d^{-\gamma+\eta}P|f|=o(1)$，故 $A$ 上保留正质量，条件 Jensen 得 (4)。对于整面 $(2)$ 可取全部质量；这里仅取一份严格正量。
* 对 (3) 这一根向量，还可在实际小壁上取一枚局部事件 $D$，其真概率至多 $d^{\rho-o(1)}$，使 $P_\Pi[(h_0')^2\mathbf1_{\{P(D\mid\Pi)<d^\eta\}}]\to0$，$\eta>0$ 任意固定。确实先对固定 $\eta$ 取 $D=\{Y\ge d^{-\gamma+\eta/2}\}$。在 $\{h_0'\ge d^{-\gamma+\eta/4}\}$，从 (3) 与 $Y\le d^{-\gamma-o(1)}$ 有
$$
     d^{-\gamma+\eta/4}\le d^{-\gamma+\eta/2}
                               +d^{-\gamma-o(1)}P(D\mid\Pi).
$$
  概率 $P(D)\le d^{\rho-\eta/2-o(1)}$ 同样由 (3) 的真一阶给出。先对固定 $\eta$，再把用于定义 $D$ 的指数缓慢趋零，得到所述同时成立的版本。这里 $D$ 是小盒真角事件，未令它来自某份字母。
