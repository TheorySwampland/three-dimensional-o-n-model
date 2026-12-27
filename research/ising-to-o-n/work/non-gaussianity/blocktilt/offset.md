# 偏离饱和时二荷近对的中心化反射估计

**研究推导，待复核。** 在[宽纪录混色磁链](../duplicate/mixed.md#混色的分离极限)的三维最近邻零场单位球面模型、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)原温度周期热力学极限及 W 下，沿某个 $3/2<\rho<2$ 的共同分离子列。用
$$
        P=(s^e+\mathrm i s^j)/\sqrt{g_R},\qquad
        B=(s^e+\mathrm i s^j)^2/b_R
$$
表示格点读数，下标位置为宏观点。定义
$$
        \Delta(v)=4\alpha^2G(v)^2-K(v)\qquad(v\ne0).
$$
[磁链二点界 (3)](../tensor/apply.md#结论)给 $0\le\Delta\le2\alpha^2 G^2$。以下不假定任何位移上取等。

## 结论

取严格位于同一开侧的互异点 $x,y$ 和坐标面反射 $\theta$。设
$$
      a=G(x-y),\quad p=G(x-\theta x),\quad q=G(y-\theta y),
      \qquad h=\max(p,q)\le a .
$$
真面预测算子记作 $\Pi$。有
$$
 \boxed{\quad
   \limsup_R\|\Pi[B(x)\bar B(y)-K(x-y)]\|_2^2
       \le C\big[a^2 h^2+a h\Delta(x-y)\big].
       \quad}                                                       \tag{1}
$$
这里可用[单轴 Walsh 预测](../fock/walsh.md#只变换一根轴)代替 $\Pi$，按该处先作柱宽极限。常数不依赖点和反射面。若只用未中心化的四点估计，合点时的上界会含有 $a^4$。在 (1) 中，镜侧两条边即使都远离饱和也无妨。

## 四个独立磁平移

按次序 $x,y,\theta x,\theta y$ 放四枚二荷，颜色为 $+,-,-,+$，各除以 $\alpha$。纯四点记作 $M$。两条近边 $12,34$ 的二点相同，等于
$$
           b=K(x-y)/\alpha^2,\qquad d=4a^2-b .
$$
其余两条异号边 $13,24$ 分别令
$d_p=\Delta(x-\theta x)/\alpha^2,\ d_q=\Delta(y-\theta y)/\alpha^2$。
于是 $d\le2a^2$，$d_p,d_q\le2h^2$。记 $C_*=M-b^2$，由反射正性非负。要估的平方即 $\alpha^4 C_*$，Walsh 情形只用其上界。此处 $K$ 是相应颜色二点，坐标反射对称性由原态传下。

以 $u_i$ 给每点的相应磁腿平移 $\mathrm i u_i$。按[逐点独立磁平移](../overlap/parallel.md#独立改变每处磁平移)，去掉磁指数后所得多项式 $L$ 实稳定。具体地，每组卫星都可用同一个零方向，取它与两种主方向的双线性内积均严格正，再用卫星到本组中心的磁核归一。卫星彼此不能相配，固定腿给次数的上界。送格距、靠拢同组卫星、送卫星数趋于无穷再把每组移近其中心，最后一步只保留对本组的磁平移。这一证明只用含磁腿的连通式。

写
$$
       s=u_1u_2,\quad t=u_3u_4,\quad z=u_2u_4,\quad w=u_1u_3,
              \qquad X=s-2a,\quad Y=t-2a .
$$
则有恒等式
$$
 \begin{aligned}
 L={}&(XY-2p z-2q w+4pq)^2\\
     &-d(X^2+Y^2-8a^2)
          -d_p(z^2-4qz)-d_q(w^2-4pw)\\
     &+M-16(a^2+pq)^2 .                                            \tag{2}
 \end{aligned}
$$
确实首行是[双副本](../duplicate/square.md#平方的常数扰动)的匹配多项式平方，其每条配边付 $-2$ 倍磁核。含磁腿的连通式与实际模型相同。只改一条纯二点后，其余两处只计至少含一枚变量的项。例如改 $13$ 后，$24$ 给 $z^2-4qz$。三枚纯二荷总荷非零，不贡献。全部无变量项直接用四点的常数差补齐，得到 (2)。

## 把镜侧源放在二次式的根外

改写 (2) 为
$$
 \begin{aligned}
      L&=(X^2-d)(Y^2-d)+C_*+E,\\
      E&=-4(pz+qw)XY+8pq(XY-4a^2)\\
         &\quad +4(pz+qw)^2-16pq(pz+qw)
               -d_p(z^2-4qz)-d_q(w^2-4pw).
 \end{aligned}
$$
固定
$$
            t=2a+\sqrt{d+ah},\qquad u_3=u_4=\sqrt t .
$$
于是 $t\asymp a,\ Y^2-d=ah$。作实特化后令 $u_1=u_2=u$，所得多项式是首项 $ah\,u^4$ 的实根式，必有实零点。

对任意实 $u$ 有 $s=u^2,\ |z|=|w|\lesssim\sqrt{as}$。记 $D=d+ah\le3a^2$，则
$$
 \begin{aligned}
 |E|
   &\lesssim h\sqrt{as}\,|X|\sqrt D
            +h^2(|X|\sqrt D+a^2+as)+h^3\sqrt{as}\\
   &\le \tfrac14 ah X^2+C h D(a+|X|)\\
   &\le \tfrac12 ah X^2+C' a h D .
 \end{aligned}
$$
第二行的首项按平方配掉，余项 $O(hDs)$，再用 $s\le2a+|X|$ 和 $ah\le D$。末行用了 $hD^2/a\le3ahD$。在实零点代入即得 $C_*\le C ah(d+ah)$，证明 (1)。

这里选择镜侧源只需知道近边二点。把它保持在零会在常数项中多付 $O(a^2d)$。
