# 两团同号二荷相互靠近时每处省去半幂

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge2$。取偶周期磁化率端点 $\beta_*$，先在原温度取周期热力学极限。用 $z_i=s_i^1+\mathrm i s_i^2$、$G(i,j)=\langle z_i\bar z_j\rangle$、
$$
   g_l=G(0,le_1),\quad b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle,\quad
   B(d)=\max_{1\le l\le d}(l/d)^\rho b_l,\qquad 3/2<\rho<2.
$$
令二进 $R$ 满足 $B(R)\le C_0 b_R$。以下不要求 W，不要求 $b_R/g_R$ 有正下界。

## 同号的一团可有重合

取两张各 $p$ 枚格点的表，第一张全读 $z_i^2$，第二张全读 $\bar z_i^2$。不同表的任意两点距离至少 $\delta R$，$\delta>0$ 固定，距离取最大模。以 $x_i$ 表位置，$i$ 为标签，令 $L_i$ 是相应的 $z_{x_i}$ 或 $\bar z_{x_i}$。取 $d_i$ 为到最近其它标签的距离，下截为一，上截为 $R$。置 $D_i=\sqrt{g_{\lfloor d_i/16\rfloor}}$。则
$$
 \boxed{\qquad
    0\le\left\langle\prod_{i=1}^{2p} L_i^2\right\rangle
       \le C_p\prod_i B(d_i)\frac{\sqrt{g_R}}{D_i}
       \le C'_p b_R^{2p}\prod_i (R/d_i)^{\rho-1/2}.
      \qquad}                                                       \tag{1}
$$
常数允许依赖模型、纪录参数和 $\delta$。最后一步由[单点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)给 $D_i^2\gtrsim(R/d_i)g_R$。对 $d_i$ 固定小的情形用 $g_R\lesssim R^{-1}$。与[不分正负的逐腿界](../twoplane/envelope.md#分离多点)相比，保留同号性，故每处都能以远处磁单位 $\sqrt{g_R}$ 代替一份局部磁单位 $D_i$。

## 用辅助腿承担短边

固定 $g=g_R$。对 $d_i$ 充分大的长标签，按[首个倍增轴距 (2)–(5)](../twoplane/envelope.md#分离多点)取 $64\le r_i\le d_i/256$，令
$$
       a_i^2=g_{r_i},\qquad B_i=B(r_i),\qquad
       g_{\lfloor r_i/16\rfloor}\lesssim a_i^2,\quad
       a_i^2\ge C_* D_i^2,\qquad
       B_i D_i/a_i\lesssim B(d_i).
$$
$C_*$ 只须依赖固定的标签数与模型，取得充分大。其余短标签各拆为两枚同号普通腿，记为 $U_h$。在 $x_i'=x_i+r_i e_1$ 处取与 $L_i$ 反号的辅助腿 $H_i$。考虑
$$
     F=\left\langle
         \prod_{i\ {\rm 长}} L_i(H_i+u_i)(1+v_iL_i)
             \prod_h(1+w_h U_h)\right\rangle .
$$
这是非负系数的右半平面稳定偶多项式。由[两荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)固定和截取各腿，将辅助腿的变量反演，见[同时添腿和撤去辅助腿](../armmass/commonthird.md#同时添腿和撤去辅助腿)。偶性用全体自旋反号。常数项 $M$ 满足
$$
                      M\asymp_p\prod_{i\ {\rm 长}}a_i^2
$$
由[辅助偶极分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)，因跨中心的普通配对至多 $D_iD_j$，各偶极的方向可相反。

给变量指定价格
$$
         u_i:\ \sqrt g/a_i^2,\qquad
         v_i:\ B_i/a_i,\qquad
         w_h:\ \sqrt g .
$$
下证任一二次项的系数不超过 $C_p M$ 乘两份价格。

* 没有 $v$ 时全是普通腿。每根原位置的腿给权 $\sqrt g$，每根未撤的辅助腿 $H_j$ 给权 $a_j^2/\sqrt g$，记为 $\omega$。异号普通配对至多为两权之积乘固定常数。两原腿须跨团，二点至多 $C_\delta g$。原腿配辅助 $H_j$ 时距 $x'_j$ 至少 $r_j$，二点至多 $a_j^2$。两辅助腿之间距各自中心的偏移合计不及中心距的一半，二点至多 $\min(a_i^2,a_j^2)$。故[普通多标签交换](../../large-charge/labelexchange.md#多标签交换)逐对抽取即得断言。
* 有两个 $v$ 时所有辅助腿都在。用[逐腿界](../twoplane/envelope.md#分离多点)，中心及其辅助点均以 $r_i$ 为距离下界。普通一对合付 $C a_i^2$，添腿的一对合付 $C B_i a_i$，正好得到两份价格。
* 恰有 $v_i$ 时，若另一变量为 $u_i$，因同处净荷已为 $\pm2$，系数为零。其余情形保留了 $H_i$。用[同点抽取 (5)](../../large-charge/labelexchange.md#同一双荷的两根必须一起抽)，先将 $L_i^2$ 和两枚反号伙伴 $U,V$ 一起抽出，其余用第一项的普通权。下证
  $$
           C(2x_i-U-V)
                    \lesssim (B_i/a_i)\sqrt g\,\omega_U\omega_V ,
                                                                    \tag{2}
  $$
  记号沿用[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，必要时整表共轭。右边给原腿 $L_i$ 保留普通权 $\sqrt g$，另付 $v_i$ 的价格，正是所需。

为证 (2)，令 $h(U)=g_{|x_i-U|_\infty}$，这里用 $U$ 兼表位置。普通权的逐对估计也给
$$
             h(U)\lesssim\sqrt g\,\omega_U,\qquad
             \sqrt{h(U)}\lesssim\omega_U .
$$
第二式用 $\omega_U\gtrsim\sqrt g$。两伙伴距 $x_i$ 均至少 $r_i$。在[四标签三角](../../large-charge/labelexchange.md#三角不等式)中取 $x'_i$ 为中间点，由 $G(x_i,x'_i)=a_i^2$ 得
$$
 \begin{aligned}
    C(2x_i-U-V)
      &\le\frac2{a_i^2}
         [h(U) C(2x_i-x'_i-V)+h(V) C(2x_i-x'_i-U)]\\
      &\lesssim \frac{B_i}{a_i}
                  [h(U)\sqrt{h(V)}+h(V)\sqrt{h(U)}] .
 \end{aligned}
$$
末步正用轴点链，允许伙伴之一就是该辅助腿。代入两项普通权即得 (2)。只用一次轴点链而不插入中间点，会同时对两伙伴使用平方根，漏掉此处的 $\sqrt g$。

将各变量换成共同参数除以各自价格，并以 $M$ 归一，所得常数项一的偶多项式只有纯虚根，二次系数有界。由分解为 $\prod_j(1+\lambda_j t^2)$，$\lambda_j\ge0$，全部固定系数有界。取全部变量各一次，按非负性，原矩至多 $C_p$ 乘每个长标签的 $B_i\sqrt g/a_i$ 和每个短标签的 $g$。长标签用选距，短标签用 $B(d_i)\gtrsim1$、$D_i\lesssim1$，即得 (1)。

## 分离的两窗二次和

用[宽纪录的无色圈表](../nullcone/wide.md#高次和)，记 $L_{\gamma,R}$ 为按 $R^3 b_R$ 除过的实际时间。取任意两座相隔正距的固定紧盒 $A,B_0$。对全部固定 $p<\infty$，
$$
   \boxed{\qquad
      \sup_R\limsup_{\rm vol}
        \left\|\sum_\gamma L_{\gamma,R}(A)L_{\gamma,R}(B_0)
                                             \right\|_p<\infty .
           \qquad}                                                  \tag{3}
$$
这里先取格点位置的周期热力学极限。为证 (3)，先看求和的 $p$ 次幂中圈编号全异的项，$p$ 取正整数。每圈有两枚标记，位于不同盒中。每枚圈切开给同一张时间表上的两条指定桥，全部取得它们的共同余图配分比，见[指定真空圈 (2)](../insert/sample.md#真空圈的大小)。给 $A$ 的标记全取双正，$B_0$ 的标记全取双负。每条桥恰能配一正一负，故这份正项由 (1) 按位置积分再除以 $b_R^{2p}$ 上控，常数只依赖 $p,N$，重复格点也允许。

令 $\tau=\rho-1/2<3/2$。将 $\prod(R/d_i)^\tau$ 展开上控为有限多张每个标签出度一、无自边的有向图的边积，边核为 $C[(1+|x_i-x_j|_\infty)/R]^{-\tau}$，位置只在固定倍数盒内。对格体积 $R^{-3}$ 倍计数测度，每行的二次和有界。从叶到圈逐次积分，每圈在一个顶点用 Cauchy 消去两条边，剩下的链逐叶处理，故有一致常数。这也允许把 $\tau$ 略微增大，位置的碰撞部分可一致舍去。

写 $s_\gamma=L_{\gamma,R}(A)L_{\gamma,R}(B_0)$。对 $s_\gamma\le1$ 的和展开 $p$ 次幂，合并重复编号后各 $s_\gamma$ 只留一次作上界，即得刚才的互异编号估计。对 $s_\gamma>1$，取包含两盒的大盒 $H$，有 $s_\gamma\le L_{\gamma,R}(H)^3$。由[高次和 (1)](../nullcone/wide.md#高次和)及 $3(3-\rho)>3$，其和有全部固定阶矩，故得 (3)。

## 去掉多圈取样的比值假设

取 $N\ge3$，仍不要求 $b_R/g_R$ 有正下界。[分离两点及多圈测度](anchor.md#只在每圈有远对的地方取极限)和该文的[权的连续性](anchor.md#权的连续性)均成立。确实由 (3) 与高次和，每组的
$$
            \sum_\gamma L_{\gamma,R}(A)L_{\gamma,R}(B_0)
                           (1+L_{\gamma,R}(H))^k
$$
有所有固定高矩，有限组相乘仍然如此。用[共同编号与单圈尾](../nullcone/wide.md#共同编号与单圈的测度)，任一组只取大编号圈的一次期望趋零，插值后对其它组的乘积也可舍去。对剩余有限编号直接取极限，因各枚圈无原子，位置对角线没有质量。对一般位置紧支测试，每组只要能选一对相隔正距的盒就可以用上述估计，取有限覆盖即可。用[分离高荷界 (1)](../armmass/commonthird.md#结论)知所有位置的联合边缘在离对角处绝对连续。识别为指定的 $K$ 时仍沿该核收敛的子列。最后按原文的 Cauchy 计算给出权的连续性。加 W 时[重复窗阶乘界](anchor.md#分层小盒的阶乘界)与[反射复制 (3)](replicate.md#反射的起步只用分离点)因而原样适用。令 $P_j(t)=(1-e^{-jt})/t$，此时 $a_j=j/(1+j)$，即可令公式不含比值。若想得到该文 (1)，还需该文 (2) 的上界。
