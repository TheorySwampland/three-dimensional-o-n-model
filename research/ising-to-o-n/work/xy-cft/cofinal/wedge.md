# 固定矩阵梯度在分隔楔上的一致上界

**研究推导，待复核。** 给定[分开两端的几何](../selection/wedge.md#几何与结论)，以 $D$ 为完整条件片，不删缝。$G_n$ 为[固定线性矩阵的中心化梯度](uniform.md#返回条件信息的二次型)，取 $\epsilon_n\le1$。记 $Z$ 为两楔任一侧的紧内有界光滑试验，$Z\Omega\in\operatorname{Dom}(1+D_{\rm p})$，且支撑及完整几何同在半径 $R\ge1$ 的时零中心双锥内。则
$$
 \boxed{\quad
      |\langle G_n,Z\Omega\rangle|
         \le c\sqrt R\big[
            \|Z\|^{1-\gamma}\|Z\Omega\|^\gamma
                          +\|(1+D_{\rm p})^{1/2}Z\Omega\|\big].
       \quad}                                                      \tag{1}
$$
$\gamma>0$ 可取[两楔上盖 (1)](../selection/wedge.md#几何与结论)中的指数。常数不依赖阶数、矩阵的最小本征值、$Z$ 的范数及光滑阶数。允许直线在该文同一小邻域运动。对该文短管角 $b$，$c$ 可取 $C b^{-2}$。对固定的这类 $Z$ 且用原分隔轴时，还有
$$
            \lim_n\langle G_n,Z\Omega\rangle
                       =\lim_{s\downarrow0}\langle G_s^{\rm slit},Z\Omega\rangle,
                                                                    \tag{2}
$$
右端为原文的开缝梯度。在本页中只以此极限作识别，(1) 自身在每个有限报告级直接成立。

## 在有限矩阵中只用一项上界

对向量 $\xi$ 写 $p=\|\xi\|^2$，$R_n(\xi)=R_{T,n}(\xi)$ 是整张检测在该向量下相对真空输出的相对熵，按 $p$ 加权。由[精确二次型](uniform.md#返回条件信息的二次型)及相对熵单调性，
$$
              -R_n(\xi)\le L_n[\xi]\le C_n(\xi)+R_n(\xi).
$$
令 $\eta_\pm=\Omega\pm t \xi$，$t>0$，$S=1+t^2p$。有
$$
       \tfrac12[R_n(\eta_+)+R_n(\eta_-)]
                      \le t^2 R_n(\xi)+S\,h_2(t^2p/S).             \tag{3}
$$
其中 $h_2$ 是自然对数的二元熵。确实将二向量归一并以 $\|\eta_\pm\|^2/(2S)$ 为权重，混合态是
$(|\Omega\rangle\langle\Omega|+t^2|\xi\rangle\langle\xi|)/S$。相对熵均值等于混合后相对熵加标号的互信息。第一项用混合前直接取 $\Omega,\xi/\sqrt p$ 两份的加权上界。第二项由数据处理不超过读数前的标号互信息，后者为这份至多二秩的混合态熵，至多 $h_2(t^2p/S)$。所有计算可只对这两向量的线性包作有限矩阵处理。对 $p=0$ 直接读取。

将 $\xi$ 乘一个相位，使 $L_n(\Omega,\xi)$ 为非正实数。对 $L_n[\eta_+]$ 用下界，再用 (3) 与 $L_n[\xi]$ 的上界，得
$$
       2t |L_n(\Omega,\xi)|
          \le C_n(\Omega)+t^2[C_n(\xi)+3R_n(\xi)]
                                    +2S h_2(t^2p/S).
$$
置 $A=C_n(\xi)+3R_n(\xi)+p$，$A>0$ 时取 $t=A^{-1/2}$。此时 $S\le2$。因而
$$
       |\langle G_n,\xi\rangle|
            \le C[1+C_n(\Omega)]\sqrt{C_n(\xi)+3R_n(\xi)+p}.         \tag{4}
$$
这个估计没有用 $\xi$ 对整片的严格正距，也不要求有统一的制备范数。

## 楔试验

取 $\xi=Z\Omega$，先设 $\|Z\|\le1$。条件信息用[所有输入的有界损失 (2)](uniform.md#目标与一个直接后果)，再按[整只半面并入受检端 (2)](../selection/wedge.md#将整只半面并给一端)得到
$$
           C_n(\xi)\le c\, p^\gamma+\|(1+D_{\rm p})^{1/2}\xi\|^2 .
$$
该证明对未开缝的完整片也成立，因将该侧条件移入受检端的链式仍然一样。对短管，$c\le C b^{-2}$ 且 $C_n(\Omega)$ 有共同常数上界，后者来自[短臂的单项上界](short.md#两次正离开口)及逐级精度。

对大盘 $M_R$ 用[两面相对熵差 (5)](../selection/first.md#在一份正形式中扣去四个模对数)及[盘模公式](../fixed/group.md#全部物理荷上的盘模量)，$K_{M_R}=\pi(RH-C/R)$，此处 $C$ 表空间反演共轭后的时间能量。于是
$$
     R_n(\xi)\le R_{M_R}(\xi)
       \le\pi R\langle\xi,H\xi\rangle+p\log(1/p).
$$
确实 $\xi/\sqrt p$ 在该盘对易侧的态受真空态的 $1/p$ 倍支配。之所以能用两面差，是因 $\xi$ 是紧内光滑算子作用真空，盘内相对熵有限，见[光滑局部制备](../selection/wedge.md#真空交叉项)同一论证。此处也可将 $R$ 略放大。由 $H\le2D_{\rm p}$，$p\log(1/p)\le C_\gamma p^\gamma$，代回 (4) 并恢复一般范数即得 (1)。

由[真实二次型的恢复 (4)](uniform.md#返回条件信息的二次型)，固定 $Z$ 时左端的配对极限是
$L(\Omega,Z\Omega)-C(\Omega)\langle\Omega,Z\Omega\rangle$。这正是原切口在[交叉项极限](../selection/wedge.md#真空交叉项)中的值，得 (2)。若 $D$ 为空，直接用[普通信息向量的等距逼近](score.md#同一线性读数)，每级的向量在整个物理空间中强收敛。
