# 真实两平面势下的三阶磁响应

**研究推导，待复核。** 用[无色圈重整](pressure.md)的四分量、三维最近邻、偶周期磁化率端点及周期选态。再设 W，沿 $3/2<\rho<2$ 二荷纪录取[混色磁链](../duplicate/mixed.md#混色的分离极限)的共同子列。先热力学后格距。无需排除纯接触子列。

令 $v\ge0$ 光滑紧支，势为 $tV$，$V=\sum_i v_i(|z_i|^2-|w_i|^2)$，$v_i=v(i/R)/(R^3b_R)$。取光滑紧支非负窗 $f$，$X(f)=\sum_i\sqrt2 x_{1,i} f(i/R)/(R^3\sqrt{g_R})$。令 $G$ 为磁极限核，$\alpha$ 为一访系数，$v$ 在算子式中为乘法。则对每个固定整数 $k\ge1$，有 $c>0$，在 $|t|\le c$ 上
$$
 \boxed{\quad
  \limsup_R\left|\frac{\langle X(f)^{2k}\rangle_t}{(2k-1)!!}
                -\left(\sum_{j=0}^3(\alpha t)^j
                               \langle f,G(vG)^j f\rangle\right)^k\right|
                       \le C_k t^4 .
       \quad}                                                       \tag{1}
$$
可极化到任意固定多个同色实窗。与[开链的二阶余项](../frame/sectorpair.md#结论)相比，消去了原图和末图的二次真空差在前两枚系数上的贡献。

## 末图中心量

以 $\Pi$ 为原图同窗 $k$ 条指定普通桥的未归一测度，$T$ 为总实际时间，$L=v\cdot T$。记
$$
  Q=1-T,\qquad R_t=S(Q,t)/S(1,t),\qquad
  A(Q)=\mathbb E_{Q,0}S_2,\quad B(Q)=\mathbb E_{Q,0} S_4,\quad
                  \Delta=A(Q)-A(1).
$$
这里 $S(Q,t)$ 是在平方半径表 $Q$ 上按零场归一的势配分，$S_j$ 是[各圈时间的幂和](pressure.md)。对任意固定 $1<p<2$，
$$
  \boxed{\qquad
      \|\Delta\|_{p,\Pi}+\|B(Q)\|_{p,\Pi}\lesssim1,\qquad
       \int \Delta\,d\Pi\to0,\quad \int L\Delta\,d\Pi\to0 .
         \qquad}                                                    \tag{2}
$$

先将 $A(Q)$ 的两点和限制在任意对集 $E$ 上。分成两个平面，将全部普通桥染到第二平面。给定末图第一平面平方振幅 $r$，只在第一平面读圈和 $S_2^A(E)$，其条件均值乘二再对 $r$ 平均，恰恢复 $A(Q;E)$。确实无色圈可独立均分两块，见[独立染色](../coloring/limit.md#给定颜色)。用[同窗染色 (3)](../traceaxis/color.md#一份公共的底层测度)，在 $\Pi$ 下给 $r$ 的边缘就是原图振幅律乘第二块同窗磁偶矩除以 $(2k-1)!!$，后者有所有固定高矩，由条件 Jensen 和磁高矩即得。

零势下，在原图给定无色圈后用公平标号，$2S_2^A(E)-A(1;E)$ 的平方均值至多
$$
              2\,\mathbb E_0\sum_\gamma
                 \left(\sum_{(i,j)\in E}v_i v_j
                                 T_i^\gamma T_j^\gamma\right)^2
$$
由[无色方差 (3)](pressure.md#给两枚不同的圈分平面)加上独立染色方差。右端一致有界，且在取距离不超过 $\delta R$ 的近对时上极限随 $\delta\downarrow0$ 消失。用上段的振幅边缘及 Hölder 即得 $\Delta$ 的 $p$ 阶界，且可在此范数中删去中心化后的近对。$B(Q)$ 直接用相同染色和原图四次和高矩即可。$L$ 的全部固定矩有界，且任意固定紧区内的最大小胞时间趋零，见[真实时间高阶界 (2)、(6)](../offdiagonal/separate.md#真实时间的高阶界)。

对余下的互离两点 $i,j$，$A(Q)$ 读数是末图的 $z_i^2\bar z_j^2$ 期望。另加 $L$ 时，在第二块用磁端 $\sqrt2 y_1$，将 $L$ 换成一枚 $\sum_i v_i (y_{1,i}^2-y_{2,i}^2)$ 的插入。由[开桥的一次切口](../frame/sectorpair.md#先按同势的两轴分面)，这两个积分均为原图物理矩除以 $(2k-1)!!$。插入位置也可先避开 $i,j$ 的小邻域。确实该误差由未扣除的远对和乘最大小胞时间控制，远对和在 $\Pi$ 下有界于 $L^p$，因它的原图均值在固定间隙下有界。

对分离表用混色磁链，普通端去碰撞可按[普通磁窗](../offdiagonal/window.md#排除一枚磁腿碰到二次标记)处理。具体地，第二平面有一枚差时实配对只在一条磁路上切一次，第一平面两枚二荷必自成双边。上界可把所有标签放到同一平面，第一平面的两枚留异号，磁腿用实部，第三枚用实部平方差，按非负平面展开即涵盖上述配法。不带差时相同。极限中任何带磁腿的连通块不能包含第一平面标签，纯三张量块因第二平面换轴为零。故两式都分解出原图 $A(1)$ 的远对因子。逐次放开间隙证明 (2)。

## 两次吸收正部

以下 $\int$ 均用 $\Pi$，先取 $0\le t\le c$。在每份末图用 $\log\cosh u\ge u^2/2-Cu^4$ 及 Jensen，再用[原图配分 (1)](pressure.md#四分量二次势在无色圈上的重整)，有
$$
            R_t\ge 1+\tfrac12 t^2\Delta-Ct^4(1+B(Q)).
                                                                    \tag{3}
$$
置 $E_t=R_t-1-t^2\Delta/2$。由[短表 (2)](../frame/sector.md#短表)，对固定 $m$ 有 $\int (1+L^m)e^{tL}R_t\lesssim_m1$。对普通端求和时每一根的相对费用至多为到最近其它端定标距离的 $-\rho/2$ 次幂，按[普通增长](../twoplane/regular.md#结论)即可，展开最近点后各边核有界于 $L^2$，逐叶再逐圈积分。故 (2)、(3) 给
$$
      \int (1+L^m)|E_t|\lesssim_m 1,\qquad
               \int (1+L^m)(E_t)_-\lesssim_m t^4 .
$$

令 $F(t)=\int \cosh(tL) R_t$。由[两种分面 (3)、(4)](../frame/sectorpair.md#再按异势的两轴分面)有 $F'(t)\le\int L\sinh(tL)R_t$。从零积分，左边用 $\cosh(tL)\ge 1+t^2L^2/2$，右边将 $\sinh(uL)$ 换成 $uL$，余项由短表给 $O(t^4)$。抵消两份 $t^2\int L^2/2$，得
$$
     \int(R_t-1)\le C t^4+
             \int_0^t u\int L^2(R_u-1)\,du ,
$$
因为 $\int L^2(R_t-1)\ge-Ct^2$。令 $a_R(t)=\int |E_t|$，$\epsilon_R=\frac12|\int\Delta|\to0$。由负部界及对 $|E_u|$ 用四阶 $L$ 矩插值，
$$
       a_R(t)\le C t^4+\epsilon_R t^2+
                         C\int_0^t u\sqrt{a_R(u)}\,du .
$$
在 $[0,t]$ 取上确界 $A$，最后一项至多 $Ct^2\sqrt A$，故
$$
          \boxed{\quad a_R(t)\lesssim t^4+\epsilon_R t^2 .\quad}    \tag{4}
$$
特别地，这里保留的末图真空差是有号量，未断言 $\|\Delta\|_{1,\Pi}\to0$。

最后在 $\int e^{\pm tL}R_t$ 将指数展开到三次，按带势短表余项为 $O(t^4)$。每个 $1\le j\le3$ 有 $\int L^j|E_t|\lesssim a_R(t)^{3/4}$，由 $4j$ 阶时间界。用 (4) 即可丢掉 $E_t$，再按 (2) 消去 $\Delta$ 的零次和一次时间项。余下的原图时间多项式由[全部普通桥占用 (1)](../saturation/zero.md#宽纪录)收敛到 (1) 右边的三次截断。固定 $k$ 时更高次贡献为 $O(t^4)$，得证。
