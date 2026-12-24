# 给定普通桥的接触预测消去交点密度的剩余方差

**研究推导，待复核。** 采用[三桥交叉矩](spoke.md)的 W、牛顿平台、$N\ge3$、$\beta_*$、可积二荷纪录和 $b/g\to\zeta>0$。$D_1=c_1(x,y;4,4)-16 a_4^2 G(x-y)$。对第二项用[两条内部线](../paint/noise.md#两处四荷的一个系数)的 $D=c_2(x,y;4,4)-72a_4^2G(x-y)^2$。则

$$
       \boxed{\qquad
          D_1=0\quad\Longrightarrow\quad D=0
             \quad\Longrightarrow\quad M=\vartheta J .
             \qquad}                                               \tag{1}
$$

$\vartheta=a_4/a_2^2$，$M$ 为同图两桥的实际格点接触极限，$J$ 是相应两条独立布朗轨迹的交点局部时间。[分散负荷 (1)](../paint/star.md#结论)已给出 $D_1=0$，故这里推出 $M=\vartheta J$。第一个蕴涵中，只需[给定第一条普通桥后的式 (2)](spoke.md#一条内部线)，无需先给定一枚真空圈的全部历史作接触预测。

## 一枚圈再带一处占用

采用[真空圈与普通桥](seam.md#抽样与结论)的 $x_\lambda(v),C_{\lambda\gamma}(w),d\Omega$，先不加额外桥。取非负光滑紧支窗 $w,v$，两者的支撑可用一张坐标面以正间隙分开。共同端窗 $f$ 取在 $v$ 同侧，与面有正距，仍以 $G(f,f)=1$ 归一，写 $p=Gf$。有

$$
       \lim_R\int C_{\lambda\gamma}(w)x_\lambda(v)\,d\Omega
            =\theta\vartheta\alpha^3
                  \iint w(x)v(y)p(x)^2 G(x-y)^2\,dx\,dy .
                                                                    \tag{2}
$$

先标出相遇点 $i$ 和圈上另一点 $j$。开根并在另一点切开，给两段 $i$ 到 $j$ 及两段 $i$ 到 $f_R$，各按 $\sqrt2 s^1$ 读。零向量展开中同组不能配对，$i$ 处四腿全接给 $j$ 和两根外腿，共 $4!$ 种。因 $z=s^1+\mathrm i s^2$ 的端收缩二抵消每端改成 $\sqrt2$ 的因子，左侧格点量是

$$
          \frac{\theta}{24Ym}\sum_{ij} w(i/R)v(j/R)
                               \langle z_i^4\bar z_j^2\bar z_{f_R}^2\rangle .
                                                                    \tag{3}
$$

在分面上反射，$g^{-2}z_i^4$ 的反射平方范数一致有界，由[钉点同号比较](../reconnect/pin.md#钉点后的同号源)给 $H_4(i,\vartheta_{\rm sp}i)\le H_2(i,\vartheta_{\rm sp}i)^2$，这里 $\vartheta_{\rm sp}$ 表空间反射。故 (3) 中 $m^{-1}\sum_j v(j/R)\bar z_j^2$ 可用

$$
       \alpha \int v(y)\bar z_{(\eta_{\epsilon,y})_R}^{\,2}\,dy
$$

替代，先格距再平滑，误差趋零。确实由[二荷余核消失](selector.md)，二荷场等于磁 Wick 平方，复零向量方向无自收缩。替代误差乘 $\bar z_{f_R}^2$ 后在通常二阶范数也趋零，由固定高矩插值；所有这些窗保持在同一侧。用[单点系数 (1)](../paint/product.md)极化，剩下的四条普通反号腿在 $g^2$ 单位下给 $4!a_4\,p(x)^2(G\eta_{\epsilon,y})(x)^2$。固定平滑时可在紧区积分，因点腿与磁窗有统一界，亦可先用有限和逼近。消去平滑和单位后系数是 $\theta\alpha a_4/\zeta^2=\theta\vartheta\alpha^3$，得 (2)。

## 自返段的截断

现在有两条同窗桥 $1,2$。由[同图真空圈的交叉式 (3)](../paint/noise.md#用一枚真空圈连接两条桥)，

$$
        \int M_{12}(w)M_{12}(v)d\Pi_2
            =\frac4\theta\int C_{\lambda1}(w)C_{\lambda2}(v)\,d\Omega ,
                                                                    \tag{4}
$$

这里 $d\Omega$ 加了第二条普通桥。取非负光滑紧支 $u$，在 $\operatorname{supp}v$ 的邻域至少为一。右侧可乘 $\chi_\epsilon(x_\lambda(u))=\min(1,x_\lambda(u)/\epsilon)$，在先格距后 $\epsilon\downarrow0$ 的极限不变。

事实上 (4) 逐个标记位置用相同的六条分段计算。将右侧的圈在两处共同点 $i,j$ 切开，这两段正是左侧两条桥各自在标记的 $i,j$ 之间的段。可以在两边保留这两段的 $u$ 时间之和。左侧每个标记对从 $v$ 的支撑到 $w$ 的支撑有固定正距，在每条桥上于 $v$ 端至少要走出其固定小邻域才能到另一端。在一份具有固定连续模的定标路径族内，这两段各有严格正的 $u$ 时间下界。用[实际轨迹的紧性](../saturation/zero.md#牛顿平台)先取高概率的紧集，轨迹插值与实际读格点的位置最多差一格；再由接触质量的高矩控制紧集外的费用。于是所给截断可以使用。这个步骤无需根闭迹本身的时间次序已识别。

将右侧的圈在与桥 $1$ 的接触处插入该桥，如[自返式 (2)](seam.md#将圈插回一条路)，得到一条同窗普通桥 $0$ 和剩下的桥 $2$。记 $s<t$ 是桥 $0$ 的两个接合时刻，均用格点实际时间。圈变成 $[s,t]$ 这一段。以 $M_{[s,t],2}$ 表在 $M_{02}$ 中只取桥 $0$ 该段时间，$L_{[s,t]}$ 同理。则 (4) 右侧加截断后是

$$
      4\int d\Pi_{0,2}\,\frac1Y\int_{s<t}
                  \mathbf1_{\{I_s=I_t\}} w(I_s/R)
                 \chi_\epsilon(L_{[s,t]}(u)) M_{[s,t],2}(v)\,ds\,dt .
                                                                    \tag{5}
$$

这里已经消去一枚无根圈的 $\theta$。除最后的 $M$ 以外，内层的总权至多为 $\epsilon^{-1} A_R(\gamma_0)$，其中 $A_R$ 用 $w,u$ 定义，见[自返矩 (3)](seam.md#有中间标记的同点自返矩)。故对固定 $\epsilon$，它具有一致各固定阶矩。

## 只替换第二次相遇

若 $D_1=0$，则在 (5) 内可将 $M_{[s,t],2}(v)$ 替换为 $\vartheta\alpha L_{[s,t]}(v p^2)$，固定 $\epsilon$ 后误差趋零。为证这一点，对桥 $0$ 的定标时间作固定网格分割，先截在足够长的时间。只读 $[s,t]$ 内完整包含的网格区间，每一区间前的积分权只用 $\gamma_0$，至多是上一节的总权。故[给定整桥的时段版](spoke.md#在旧桥上指定一段时间)逐项适用。网格足够细时，在紧路径族上舍去的两个端区间因 $s,t$ 的位置均在 $\operatorname{supp}w$，与 $\operatorname{supp}v$ 分离，实际不含所读的时刻。过长的路径与紧集以外的误差用总权、接触量及普通时间的固定高矩和 Hölder 处理。因此在固定 $\epsilon$ 完成替换。

替换后的式子中各量非负。可去掉 $\chi_\epsilon$ 取得上界，再去掉未用的桥 $2$，代价趋零。后一项的权由 $A_R$ 的固定倍数上控，直接用[磁场集中](../saturation/center.md#结论)。然后把自返段按原式拆回一枚真空圈和桥 $1$。得到

$$
 \begin{aligned}
  \limsup_R\int M_{12}(w)M_{12}(v)d\Pi_2
     &\le \frac{4\vartheta\alpha}{\theta}\,
                \lim_R\int C_{\lambda1}(w)x_\lambda(vp^2)\,d\Omega\\
     &= 4\vartheta^2\alpha^4
              \iint w(x)v(y)p(x)^2p(y)^2 G(x-y)^2\,dx\,dy .
 \end{aligned}
$$

第一行用先取格距后撤去原式中的截断。末行是 (2)，恰为 $\vartheta^2\mathbb E[J(w)J(v)]$。

## 从分离窗回到全部核

由[剩余方差公式 (1)](../paint/noise.md#两处四荷的一个系数)，上述上界给出 $D(x,y)\le0$ 于所用两窗的分离区域。更具体地，可先固定两个有正坐标间隙的小盒，取 $f$ 支在其中第二个，$p$ 在两盒上均严格正，任取支在各盒的 $w,v$。系数 $D$ 及 $D_1$ 不依赖所选 $f$，由[位势的局部性](../paint/shift.md#位势的局部性)。用可数盒穷竭，得到 $D\le0$ 于对角线外几乎处处。因 $|D|\lesssim G^2$ 在紧区可积、无对角质量，且 $D$ 为半正定核，对每个非负窗的自身积分只能为零。故 $D=0$。再用同一剩余方差公式即完成 (1)。
