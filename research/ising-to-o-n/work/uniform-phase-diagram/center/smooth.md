# 投影后增长窗口的总变差

取三维最近邻单位球面铁磁，固定整数 $N\ge3$，逆温度在正紧区间内。设零场 $m_\beta=0$ 且有[正场幂界](../ordering/bubble.md#结论) $M_\beta(h)\le C h^\alpha$，置 $\theta=\alpha/(1+\alpha)$。取[角积分](angle.md)中的普通或斜周期环面，尺度 $M$，体积 $V$，零场律 $\mu$。以下为研究证明，待复核。

## 结论

向任意固定的 $b$ 维内部子空间正交投影，$1\le b<N$，投影表记为 $u$。令 $c=N-b$，定义
$$
       \gamma=\min(2,1+c/4),\qquad
       \lambda_*=\frac{\theta\gamma}{2(1+\gamma)} .
$$
在 $c=4$ 时将 $\gamma$ 改为任意固定的 $1<\gamma<2$。给任意整图概率 $\lambda$，置
$$
      \delta=V^{-1}D(\lambda\Vert\mu)+1/M.
$$
取一族非空窗口 $S$，各窗至多 $k$ 个点，每个点至多落入 $B$ 个窗，窗数至少 $V/(Bk)$。则按等权平均有
$$
     \boxed{\quad
        \operatorname{av}_S
            \|\lambda_{u_S}-\mu_{u_S}\|_{\rm TV}
                      \le C_B \sqrt k\,\delta^{\lambda_*}.
           \quad}                                                   \tag{1}
$$
普通周期可将 $1/M$ 改为 $M^{-2}\log^2(2M)$，用[周期误差 (3)](finite.md#零磁化点)。对全部平移也有 (1)，无需 $B$ 有界，因为每点出现 $|S|$ 次而有 $V$ 个带编号的窗。相比于[全自旋逐点耦合](hamming.md)，这里只比较投影，利用未观测方向的余量和单点条件密度的二阶正则性。窗口内部无距离限制。

## 一　加噪再按单点先验抽样

投影先验 $\sigma$ 在单位球 $U\subset\mathbb R^b$ 内相对体积元的密度为
$$
                 q(u)=C_{b,c}(1-|u|^2)^{c/2-1}.
$$
取非负、光滑、支在单位开球内的径向函数 $\varphi$，归一为 $\int\varphi^2=1$。给定 $u$，先取 $y=u+sZ$，其中 $Z$ 的密度为 $\varphi^2$，$0<s\le1/16$。再按先验为 $\sigma$ 时给定 $y$ 的后验抽 $u'$，构成核 $P_s(u,du')$。于是 $P_s$ 对 $\sigma$ 可逆，且 $|u'-u|\le2s$。对任意有限表 $v,w$，
$$
   \left\|\bigotimes_i P_s(v_i,\cdot)-
                    \bigotimes_i P_s(w_i,\cdot)\right\|_{\rm TV}
              \le \frac Cs\left(\sum_i |v_i-w_i|^2\right)^{1/2}.      \tag{2}
$$
事实上只比较第一步的噪声记录即可。各点两密度平方根的二范数距离至多为 $\|\nabla\varphi\|_2 |v_i-w_i|/s$。乘积律的这段距离平方至多为各点距离平方之和，由平方根内积相乘直接展开。总变差不超过这段距离。

若 $f$ 在闭球上二阶连续可微，则
$$
                  \|P_s f-f\|_{L^2(\sigma)}
                                \le C\|f\|_{C^2}s^\gamma .           \tag{3}
$$
记 $d=1-|u|$。当 $d\ge4s$，$|y-u|\le s$ 时，$y$ 的 $s$ 球内密度比 $q(v)/q(y)=1+O(s/d)$，由对数一阶导数界。后验中的噪声核关于 $y$ 偶，故 $|\mathbb E[u'-y\mid y]|\le C s^2/d$。又 $\mathbb E[y-u\mid u]=0$。当 $d<4s$，用总位移上界。合并两段作 Taylor 展开便得
$$
       |P_s f(u)-f(u)|\le C\|f\|_{C^2}\frac{s^2}{s+d}.
$$
平方后积分，靠边的贡献由 $C s^4\int_0^{1/2} d^{c/2-1}(s+d)^{-2}\,dd$ 控制，在 $c=4$ 多一个对数，得到 (3)。

## 二　在独立点集上恢复真实核

将图按有界个颜色分成独立点集。固定一个颜色 $I$，给定外部的全自旋，$\mu$ 在 $I$ 上为单点 Gibbs 核的乘积。每点总邻场模有统一上界，将其分成投影方向 $a$ 和正交补 $a'$，单点投影的密度相对 $\sigma$ 为
$$
          f(u)=C(a,a')e^{a\cdot u}
                    \int_{S^{c-1}}e^{\sqrt{1-|u|^2}\,a'\cdot v}\,d\sigma_c(v).
$$
$c=1$ 使用两个等权符号。该密度一致离零且 $C^2$ 范数一致有界，因为展开角积分后只留偶次幂。经过 $P_s$ 后密度为 $P_s f$。故由 (3)，每点密度平方根的二范数距离至多为 $Cs^\gamma$。

令 $P_s^I$ 在窗内属于 $I$ 的点独立作此操作，其余不动。按 (2) 证明中的乘积比较并将外部平均，
$$
             \|\mu_{u_S}P_s^I-\mu_{u_S}\|_{\rm TV}
                                      \le C\sqrt{k}\,s^\gamma .       \tag{4}
$$
对于 $\lambda$，给定整图 $I^c$ 上的全自旋，以 $D_S$ 表示 $I\cap S$ 上 $\lambda$ 的条件边缘相对上述 Gibbs 乘积核的熵。则
$$
                  \operatorname{av}_S\mathbb E_\lambda D_S
                               \le B^2 k\,D(\lambda\Vert\mu)/V .
$$
按固定次序写 $I$ 上的条件相对熵链。取边缘时每一项只给定较少的前驱，参考核仍是同一单点核，按凸性该项不增。每点被计算至多 $B$ 次，整份条件熵由全图熵控制，得上式。全平移情形同证，重数除以窗数至多 $k/V$。

故在 (4) 左侧换成 $\lambda$ 时，先将 $I\cap S$ 的条件边缘换成该乘积核，用 (4) 的条件证明，再换回。两处误差按 Pinsker 及 Cauchy 在窗口平均下至多 $C_B\sqrt{k\delta}$。各颜色的核对易且总变差收缩，逐项望远镜后，对所有点同时作 $P_s$ 的误差仍至多 $C_B\sqrt{k}(s^\gamma+\sqrt\delta)$。

## 三　只在加噪记录上使用输运

可设 $\delta$ 充分小。取一根垂直于投影空间的轴，按[正场投影耦合 (3)](hamming.md#一沿被略去的轴加场)，在场 $h=\delta^{1/(1+\alpha)}$ 得到 $\lambda,\mu$ 的耦合满足
$$
                   V^{-1}\sum_i\mathbb E|u_i-u_i'|^2
                                      \le C\delta^\theta .
$$
斜周期时的压强比较见[角积分 (4)](angle.md#二按一个平面比较全部盒子)。在这份耦合中只比较加噪后的窗口，由 (2) 与窗口重数，平均总变差至多为 $C_B\sqrt k\,\delta^{\theta/2}/s$。加上两份第二节的误差，取 $s=\delta^{\theta/(2+2\gamma)}$ 即得 (1)。
