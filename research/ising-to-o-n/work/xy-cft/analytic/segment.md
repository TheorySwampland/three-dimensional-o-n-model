# 任意短访问段上，柱配准后的两端差小于长度的任意预定幂

**研究推导，待复核。** 三维临界自由 XY，$Q$ 是无非磁三次正底的不动磁聚点，使用一组固定的[实际报告和检测柱](twostep.md)。以下长度只计同一访问中的实际轴步。待比较的两端可以离 $Q$ 远于它们的互距，比较过程不需要取某个正的不动律与任何一端相减。

## 有高矩上盖时连续降阶

先考虑两条实际链。固定 $\rho\ge2$、$N\ge2$、$C_f>0$ 与 $\gamma_f>0$。有固定 $w\ge\rho,\ C_0>0,\ \lambda_0>0$，使下述结论成立。设 $\delta\downarrow0,\ L_\delta=\log(e/\delta)$，规定
$$
                  d_{w,a}(j)\le C\delta e^{\lambda_0 |j|}
                                   \quad (|j|\le C_0 L_\delta)
                                                                    \tag{1}
$$
其中 $a\ge4$ 任取，记号见[两条链的距离](duality.md)。两条链在此窗口内趋于同一 $Q$，真壁余量除以 $L_\delta$ 趋于无穷。则有某个有限 $a_f\ge4$ 使
$$
 \boxed{\begin{aligned}
      d_{\rho,a_f}(j)&\le C' e^{\gamma_f|j|}
                                 (|\Delta x|+\delta^N)
                              &&(|j|\le C_f L_\delta),\\
       |\Delta u|&\le o(1)|\Delta x|+O(\delta^N),\\
      (p_j-q_j)f&=D_{J^{-1}\Delta x}f
                     +o_f(1)|\Delta x|+O_f(\delta^N)
                              &&(j,f\text{ 固定}).
 \end{aligned}}                                                      \tag{2}
$$
所需真壁及通道可以保持不变，$w,C_0,\lambda_0$ 及层权依所要的阶选择。固定倍因子允许吸收到 $\delta$ 的定义中，在最外层窗口预留倍数即可。

取整数 $k$ 使 $(3/2)^k\ge N$。按[降一档 (2)](amplify.md#从一份窗口进入另一份窗口)从最后一档反向选出 $k$ 档的输入矩与折扣率。窗口也从末档选起。初档以 $d=C'\delta$ 作输入，从第二档起可用
$$
                  d_l=C_l\big(|\Delta x|+\delta^{(3/2)^l}\big)
                                      \qquad(1\le l<k).
$$
因 (1) 控制固定检测柱，$|\Delta x|\le C''\delta$。故 $L_\delta-O(1)\le\log(e/d_l)\le (3/2)^l L_\delta+O(1)$。前一档的输出窗口取为后一档所需窗口的 $3(3/2)^k$ 倍即足够。空间权在每次实际使用时沿正向确定，不会改变已定的输入矩和窗口。每次用 $d_l^{3/2}\le C_l'(|\Delta x|^{3/2}+\delta^{(3/2)^{l+1}})$，在 $o(1)|\Delta x|$ 中吸收 $|\Delta x|^{3/2}$，得 (2)。

## 最短的时间段不要求两端可比较

取同一访问内 $t_i=t_0+i\ell,\ \ell=\log b$，写 $x_i=(p_iF_\alpha)_\alpha$，$u_i=x_{i+1}-x_i$。给定 $0<\beta<\xi/2$，按[速度与时间尾](../precision/depth.md#实际速度的有效段)记
$$
       s_i=e^{-t_i^\beta},\qquad
       w_i=H_\nu(t_i)+s_i .
$$
取晚段的两端 $h<k$，两端磁律趋于 $Q$。在所用段内固定同一通道、两侧各有足够的重启历史。令
$$
       \delta=\sum_{i=h}^k w_i \ \longrightarrow 0 .
$$
$w_k$ 也列入，仅多一端的费用。对任意上述目标，可按 (1) 所需的有限 $w$ 选择[相邻强矩](score.md#结论)的参数及 $\nu$。则对
$$
                      p_j=p_{k+j},\qquad q_j=p_{h+j}
$$
使用 (2) 有效，等式左侧下标读为相对时间，右侧为原轴时间。特别有
$$
 \boxed{\quad
       d_{\rho,a_f}(p_k,p_h)\le C\big(|x_k-x_h|+\delta^N\big),
         \qquad
          |u_k-u_h|\le o(1)|x_k-x_h|+C\delta^N .
       \quad}                                                       \tag{3}
$$
在 $\delta$ 中可把 $w_i$ 换成 $|u_i|+s_i$，因为按[固定柱检测](../precision/speed.md#固定柱检测)和[时间尾的一步上盖](../taylor/chart.md#时间尾占优时不丢掉步)有 $w_i\asymp|u_i|+s_i$。

确实，由[双向时间余量 (1)](../precision/depth.md#到最近一次出界的积分)应用于两端，$L_\delta$ 的任意固定倍均在优先区内部，且两端这些偏移的磁律都趋于 $Q$。假如中段有其它聚点，在从首端到首次离开一只固定小球的路上，对[实际磁矩速度](../copy/speed.md#实际磁坐标)积分即可得到矛盾。具体地先取比该球更大且仍在可用片内的邻域作访问域。到首次出小球为止的段离此域右端有趋于无穷的余量，由[有界时间平移静止](../equator/global.md)及两球间的正距离。故 $\sigma(t)$ 中到任一端的指数项之和为 $o(1)$，其它项和至多 $C\delta$，用相邻固定时间上 $H_\nu$ 的可比即可。所有固定互离磁矩都与首端趋同，不能到达球面。因此整个中段也趋于 $Q$。

在某一固定可用域的同一次访问中，原地及各偏移只用固定规则。每步的 $a(t_i)$ 可按 $C w_i$ 上盖。若不然取中段反例列，其磁律趋于 $Q$，按同一双向余量，$\sigma(t_i)$ 已小于 $w_i$ 的任意固定幂加 $s_i$。按[相邻混合差的整步求和](score.md#结论)，得 $d_{w,4}(p_k,p_h)\le C\delta$。再从两端各自向 $j$ 的方向移位。沿 $|j|\le C_0L_\delta$，由[实际速度 (3)](../precision/depth.md#实际速度的有效段)和 (1) 所需的 $\lambda_0>0$，这些步在相应强矩的总费用至多
$$
               C(w_h+w_k)\sum_{v=0}^{|j|}e^{\lambda_0 v/2}
                              \le C'\delta e^{\lambda_0 |j|} .
$$
故 (1) 成立，得到 (3)。这里沿实际轴先在概率根坐标中求和，再一次换回混合差，未重复乘比较常数。

若一列段另有 $|x_k-x_h|\ge\delta^A$，$A$ 任意固定，取 $N>A$ 即得整表强距离与柱差同阶，速度差为 $o(|x_k-x_h|)$。若柱差小于长度的所有幂，则 (3) 只把这种性质传给各高矩强距离和速度差。没有从短段结论推出一般访问的总长度有界。
