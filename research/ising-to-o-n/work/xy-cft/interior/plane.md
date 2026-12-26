# 给定整面任意资料后的正隙弱 Poincaré 估计

**原格定理，研究推导待复核。** 取三维最近邻零场自由 XY，$\beta_\chi$。用[原格的尺度界 (1)](../twoleg/design.md#单步的原格输入)、[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)和[真外部格差 (3)](../aperture/kernel.md#完整外部预测)，不要求 W。这里给出[共同标签的检验 (8)](../screening/gradient.md#剩余检验)在报告与条件平面留有固定间隙时的版本。间隙趋零时，所需的幂数会增大。

## 结论

以格长 $R$ 为单位，令 $\Pi=\{i_3=0\}$。给定任意只读 $\Pi$ 的记录 $Z$，可包括整张真角表。允许独立私有通道。对 $Q_{C_0 R}$ 内 $|i_3|\ge\delta R$ 的点读
$$
        Y_i=X_i+G_i,\qquad X_i=\sqrt{v_i}\,s_i,\qquad
            0\le v_i X_R^{\rm box}\le C_0 L .
$$
这里 $0<\delta\le1$，$L\ge2$，$C_0\ge1$ 固定，$X_R^{\rm box}$ 是全格普通二点的盒和。$G_i$ 为独立标准双色高斯，与真场和其它私有随机数独立。计划由至多 $J$ 个轴向长方体分片，每片上强度恒定。可将未读点补为纯噪声，亦可只保留已读点。另有独立的公开参数时，对每个计划分别给出下述估计。

任给 $\eta>0$，可取 $B\le C_{\eta,C_0}\delta^{-2}$。对 $[0,1]$ 值函数 $h=h(Z,Y)$，在 $Y$ 上光滑，在 $Z$ 上只须可测，有
$$
 \boxed{\quad
   E\operatorname{Var}(h\mid Z)
       \le \eta+C_{\eta,C_0,\delta,J} L^B E\|\nabla_Y h\|^2
                           +o_{R\to\infty}(1) .
       \quad}                                                       \tag{1}
$$
余项在每个固定 $L$ 上对所列计划和读数一致。因而也可对公开参数平均，或取格距趋零的超滤极限。$J$ 可在指定所需导数误差次数后选取，**不进入 $B$**。若有一侧为空，可用 $B\le C_{\eta,C_0}\delta^{-1}$。

## 任意联合事件的移动

设 $W$ 只读非正时间的全部或部分资料，$V$ 只读 $Q_{C_0R}$ 中时间不小于 $\delta R$ 的角。双方都可使用独立的私有随机数。把 $V$ 的整套位置沿正时间移动 $j$ 步，记为 $V_j$。对任意可测 $0\le f\le1$，记 $p(j)=E f(W,V_j)$。若 $0\le j\le DR$，$D\ge1$，则
$$
      p(j)\le C_{\delta,C_0}
          \left(p(0)^\theta+\exp(-c\theta\delta R)\right),
                       \qquad \theta=\frac{c\delta}{1+D}.          \tag{2}
$$
常数 $c>0$ 可取绝对常数。这里不要求 $f$ 是两端读数的乘积。

令 $P$ 为沿整面的一步转移，以真实面律作内积。由[整层转移](../../ising-ii/plane.md)和半整面反射正性，$P$ 为保序的自伴正半定压缩，保常数。取 $d=\lfloor\delta R/2\rfloor$。令 $H$ 为时间 $d$ 的整面，$T$ 为 $V$ 使用的全部真角。由[乘积支配及分解 (1)](../../ising-ii/compact.md#不同参考律之间的分解)，有概率 $q$ 及非负密度
$$
       \Pr(T\in dy\mid H)=v_y(H)q(dy),\qquad
           \int\|v_y\|_2^2 q(dy)\le K_{\delta,C_0}.
$$
这里用该文证明中**单侧**的 Hilbert–Schmidt 估计，把有界的 $T$ 区和整面隔开。$q$ 不是必取的真实边缘。把两组私有数积分掉，再把 $W$ 给定零面作预测，得到 $u_y$，$0\le u_y\le1$。则
$$
    p(j)=F(d+j),\qquad
    F(z)=\int\langle u_y,P^z v_y\rangle q(dy)
         \quad (\Re z>0) .
$$
在 $j$ 使 $d+j$ 为非负整数时用对应的整数幂，包括 $P^0=I$。$F$ 在右半平面全纯，上界 $\sqrt K$，由谱演算和积分 Cauchy 得到。

对整数 $0\le k\le d$，记 $w_y=v_y\wedge M$，$M\ge1$。置 $a_y=\min(u_y,P^k w_y)$。由[正转移的比较 (3)](../charge/positive.md#零点传回一段区间)，
$$
       (E a_y)^2\le\langle a_y,P^{d-k}a_y\rangle
              \le \langle u_y,P^dv_y\rangle,\qquad
       \langle u_y,P^k w_y\rangle\le M E a_y .
$$
舍掉的部分经 $q$ 积分至多为 $K/M$，因 $u_y\le1$。故
$$
                 F(k)\le M p(0)^{1/2}+K/M
                        \le C_K p(0)^{1/4},                        \tag{3}
$$
最后取 $M=p(0)^{-1/4}$，零值时送极限。

对 $F(dz)$ 作[有界插值](../entropy/log.md#在正整数时间作有界插值)。具体取 $N\le c_1d$ 枚节点 $x_i$ 在 $[1/4,1/2]$ 中，节点乘 $d$ 是整数，间隔至少 $c_2/N$。取 $b_x(z)=(z-x)/(z+x)$，
$$
      H_*(z)=\sum_i F(dx_i)
                 \prod_{r\ne i}\frac{b_{x_r}(z)}{b_{x_r}(x_i)} .
$$
分母乘积的绝对值至少为 $(c_3/N)^{N-1}(i-1)!(N-i)!$，节点按序，故 $\|H_*\|_\infty\le C_K e^{C N}p(0)^{1/4}$。差 $F(dz)-H_*$ 除以全部 $b_{x_i}$ 不增加上界。对 $s=1+j/d$ 有 $\prod_i|b_{x_i}(s)|\le e^{-cN/s}$。取 $N$ 为充分小的固定倍数乘 $\min(d,\log(1/p(0)))$ 的下整，若小于一用平凡界。这就给 (2)。先取下半面的读数并入 $W$，移动上半面。再将移动后的上半面并入反向的 $W$，移动下半面。所得估计中 $p(0)$ 的幂降为 $\theta^2$，余项 $O_{\delta,C_0,D}(e^{-c_{\delta,D}R})$。不必把 $W$ 的直径放入上界。

## 有正间隙的高频预测

下面把逐点白表换为多项式数目的光滑窗。用 $a_s^2$ 表全格轴向普通二点。由[尺度界](../aperture/kernel.md#两阶接线)可取 $1/2<\nu<3/4$，使 $a_r/a_s\le C(s/r)^\nu$ 对 $1\le r\le s$ 成立，且 $X_R^{\rm box}\asymp R^3 a_R^2$。以下所有固定阶范数均在真实联合律中。

取 $\epsilon=L^{-P_0}$，$P_0$ 是稍后选的固定大数。在各分片中放边长 $\lfloor\epsilon R\rfloor$ 的小立方格。可从同一格网只取完整落在分片中的格，舍去的体积至多 $C_{J,C_0}(\epsilon+R^{-1})R^3$。每格每色取一枚按格点二次归一的光滑窗，离格面 $\epsilon^2R$ 以上为常数，靠格面以该宽度光滑截到零。记对应的正交投影为 $E$，余投影为 $F$。本节以 $\mathbb E$ 表期望。写
$$
               m=\mathbb E[X\mid Z,Y] .
$$
有固定 $C,\rho>0$，对每个 $p\ge2$，当 $R$ 依赖于 $L,\delta$ 充分大时，
$$
  \big\|\ |m|\ \big\|_p\le C_{p,\delta,C_0}L^C,\qquad
  \big\|\ |Fm|\ \big\|_p\le C_{p,\delta,J,C_0}L^C \epsilon^\rho .    \tag{4}
$$
$C,\rho$ 不随 $p,J,\delta$ 变化。与[给定真角时的光滑窗](../sampling/window.md#一致去掉高频)相比，此处用正间隙直接估计 $m$，包括最初给定 $Z$ 后的预测。

先取 $r\asymp \delta R L^{-2}$，常数足够小，使 $v_i X_r^{\rm box}\lesssim1$。由[匹配预测 (4)](../witten/lattice.md#模型与位置)，全部点的 $\mathbb E[s_i\mid Z,Y]$ 的 $p$ 阶范数至多 $C_{p,\delta,C_0} L^C a_R$，因各点周围半径 $r$ 的开盒内未给真角。按所用尺度界与[全正边界](../aperture/kernel.md#两阶接线)，该预测的两项输入都具备。允许任意逐点降剂量。乘 $\sqrt{v_i}$ 后取平方和即得首式，舍去的小格外位置再多 $\sqrt\epsilon$。不妨先给整张零面或只给 $Z$，后一种情况在每个条件先验中也保留各开盒 Gibbs 核。

取 $b=\epsilon^{1/3}$，选 $P_0$ 足够大，令 $10bR<r$，这里可先限 $L$ 足够大，阈值只依赖 $\delta,C_0$。对每座完整小格，先略去格心周围半径 $bR$ 内的报告。对该格中每个 $i$，前后两个自旋预测之差在 $p$ 阶的平方范数至多
$$
      C_{p,C_0}\frac{L}{X_R^{\rm box}}
            \sum_{|j-i|_\infty\le 2bR} a_{1\vee |j-i|_\infty}^4
                        \le C_{p,C_0} L a_R^2 b^{3-4\nu}.
$$
确实增读这一组报告时，创新鞅的系数是 $\sqrt{v_j}$ 乘两自旋的后验协方差，按[真实更新 (8)](../witten/lattice.md#按真实噪声分部积分)作矩估计。用同文 (4) 在两只半径同阶于点距、互不相交的开盒上，得协方差的 $p$ 阶范数至多 $C_p a_{1\vee |j-i|_\infty}^2$。两点过近时用一。该论证对各格分别进行。

删去近处报告后，同格两点的自旋预测之差至多 $C_p a_{\lfloor bR\rfloor}\epsilon/b$，预测本身至多 $C_p a_{\lfloor bR\rfloor}$，均在 $p$ 阶。因为其余资料都是远处真角的私有处理，故可用[真外部任意阶格差 (3)](../aperture/kernel.md#完整外部预测)的一阶及零阶，取条件平均即可。于是用一个中心的删后预测乘格内截断窗近似，除去 $\sqrt{v_i} a_R$ 的单位后，平方平均开根的误差至多
$$
       C_{p,C_0}\left(
             \sqrt L\, b^{(3-4\nu)/2}
                         +b^{-\nu}(\epsilon/b+\sqrt\epsilon)\right).
$$
窗边被改动部分的体积比例是 $O(\epsilon)$。三项都含 $\epsilon$ 的正幂。用 Minkowski 合并各格再用最佳正交投影，即得 (4)。

## 截断后删除投影的补空间

写 $(U,V)=(EY,FY)$，以真实律 $\mu$ 为准，令
$$
     S=\log\frac{d\mu(Z,U,V)}{d[\mu(Z,U)\otimes\gamma_F]},
$$
$\gamma_F$ 为补空间标准高斯。取 $P_0$ 充分大使 (4) 第二式右端为 $O_{p,\delta,J,C_0}(L^{-2})$。则对任意预定 $A$，
$$
   \Pr_\mu(|S|>1)\le C_{A,\delta,J,C_0}L^{-A},
         \qquad \|\ |\nabla_{U,V} S|\ \|_{p,\mu}
                                      \le C_{p,\delta,C_0}L^C .    \tag{5}
$$
由[高频似然 (1)–(2)](../isolation/project.md#一个有限投影的条件密度)，给定 $Z,U$ 增读 $F$ 表时，$F X$ 的预测在各时刻都是最终预测 $F m$ 的条件平均。对数似然为创新鞅加其二次变差的一半，故 (4) 和任意固定阶矩足够。梯度是 $m$ 与 $\mathbb E[EX\mid Z,U]$ 之差。所有估计在 $Z$ 上按真实边缘平均。

取光滑 $0\le\chi\le1$，$[-1,1]$ 上为一，$[-2,2]$ 外为零。令
$$
          g(Z,U)=\int\chi(S)\,h(Z,U,V)\,d\gamma_F(V),\qquad
                        D_h=\mathbb E_\mu\|\nabla_Y h\|^2 .
$$
则有
$$
  \mathbb E_\mu|h-g|^2+\mathbb E_\mu\|\nabla_U g\|^2
                      \le C D_h+C_{A,\delta,J,C_0}L^{-A}.          \tag{6}
$$
事实上 $|\nabla(\chi h)|^2$ 在参考积律下的积分由右边上盖，因在截断支撑上参考律至多是真实律的 $e^2$ 倍。导数落到截断时用 (5) 及 Cauchy。对 $V$ 使用普通高斯 Poincaré 得到 $\chi h-g$ 的参考二阶误差，换回真律时在 $|S|\le1$ 仅付 $e$，其余用有界性和 (5)。$U$ 导数用 Jensen。若 $D_h$ 有限，所用弱微分也可在参考律中先作紧支截断再取极限。这里不需要对 $Z$ 微分。

以 $m_0=\dim E\le C_{C_0} L^{3P_0}$，$\sigma=(1+m_0)^{-1/2}$，再令 $\widetilde g$ 为 $g$ 在 $U$ 上卷积标准差 $\sigma$ 的高斯。逐点有
$$
    0\le\widetilde g\le1,\qquad
    \|\nabla\widetilde g\|\le C/\sigma,\qquad
    \|\nabla^2\widetilde g\|_{\rm op}\le C/\sigma^2 .
$$
且以 (6) 右边为 $D_*$，有
$$
       \mathbb E_\mu|g-\widetilde g|
                      +\mathbb E_\mu\|\nabla\widetilde g\|
                                              \le C\sqrt{D_*}.     \tag{7}
$$
对固定移量 $v$，$(Z,U+v)$ 对 $(Z,U)$ 的密度比在二阶至多 $e^{|v|^2/2}$，可先给全部真场再由高斯平移得到。对 $v=\sigma N$，$N$ 为独立标准高斯，$\mathbb E[(1+|v|)e^{|v|^2/2}]$ 一致有界，$m_0=0$ 时无需移动。将导数沿线段积分，及对卷积梯度直接平均，即得 (7)。

## 沿法向移到远处

先把上半面的整组窗向上移 $\lfloor DR\rfloor$ 步，再把下半面的整组窗向下移同样距离。各自在移动时把本组报告中的独立高斯以相同速度转过 $\pi/2$，转向一份新的独立高斯。写 $U_j$ 为当前低频读数，$U_0=U$。每个时刻的两组噪声均是独立标准高斯。$Z$ 始终不变。故把 (2) 用于 $\sigma\|\nabla\widetilde g\|/C$，再用 (7)，得
$$
    \sup_j\mathbb E\|\nabla\widetilde g(Z,U_j)\|
        \le C_{\delta,C_0,D}\sigma^{-1}
                  \big(D_*^{\theta^2/2}+e^{-c_{\delta,D}R}\big).
                                                                    \tag{8}
$$
若 $D_*>1$ 可直接用确定性梯度上界。单侧情形用 $\theta$ 代替 $\theta^2$。

有固定 $C_1$，使
$$
       \mathbb E|U_{j+1}-U_j|^2
                            \le C_{C_0}L^{C_1}/R^2 .
$$
噪声转动的平方代价至多 $C m_0/R^2$。每枚归一窗作一步格差的格点二范数至多 $C/(\epsilon^2 R)$，由光滑截断及格点归一得。权系数不随移动变化，信号项在每枚窗上的方差由普通二点绝对行和 $C X_R^{\rm box}$ 及精度上界控制。故 $C_1$ 不随 $J,\delta,D$ 变化。由 Taylor 公式、梯度的确定上界与 (8)，对每一步的一阶项用 Cauchy，二阶余量用 Hessian 的逐点上盖。合计给末值 $U_*$，
$$
   \mathbb E|\widetilde g(Z,U_*)-\widetilde g(Z,U)|
        \le C_{\delta,C_0,D}L^{C_2}D_*^{\theta^2/4}
                                      +o_{R\to\infty}(1).           \tag{9}
$$
$C_2$ 仍为固定常数。

当 $D$ 充分大时，末值两组可同时换成彼此独立且独立于 $(Z,Y)$ 的样本，总变差代价至多 $C_{C_0}D^{-\alpha}$，某个 $\alpha>0$。事实上每组末值只用一座半径 $C_0 R$ 盒及新的独立高斯，距其它全部原格记录至少 $DR/2$。用[任意真外部的预测 (3)](../aperture/kernel.md#完整外部预测)的普通零阶逐组拆下即可。故以 $\widetilde g$ 在替换末值上的评价作为 $h$ 的比较读数，替换后两者给定 $Z$ 独立。其平方差均值至少为 $\mathbb E\operatorname{Var}(h\mid Z)$。差值至多一，合并 (6)、(7)、(9)，先取 $D=D_{\eta,C_0}$ 充分大，再取 $A$ 充分大，使各个误差合计低于 $\eta/2$，允许先限 $L$ 充分大。最后
$$
      C_{\delta,C_0,D}L^{C_2}D_h^{\theta^2/4}
              \le \eta/2+C_{\eta,\delta,C_0,D}L^{4 C_2/\theta^2}D_h
$$
由加权 Young 不等式得出。若 $D_h\ge1$ 用平凡上界。$L$ 有界的部分可在构造网格时把 $L$ 增大到前面所需的固定阈值，吸收进乘子。这证明 (1)。

本页没有控制逐点白表贴着已给真角时的条件方差。直接割去厚度 $\delta R$ 的层后，还须证明被割掉的报告不会消去需要检测的读数，或给出可在 $\delta\downarrow0$ 时继续使用的导数误差。
