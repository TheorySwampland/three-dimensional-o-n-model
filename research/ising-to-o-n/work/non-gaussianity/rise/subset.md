# 只向实际标记所在的集合收取直连一访

**研究推导，待复核。** 取[同窗两个单位](tandem.md#两个单位)的三维四分量模型、零场、偶周期磁化率端点的同温周期热力学极限、W、共同纪录、严格向外幂及有效图。保留有效内盒 $D$ 和 $F=\mathbf1_D/(s^3\sqrt{g_s})$，非负外端 $U,P$ 可任取。直连普通桥 $\mu=\mu^q_{U,P}$ 及同窗双臂 $\Pi$ 都不归一。对任意格点集 $E\subset D$，置
$$
       A_E=\int L_E\,d\mu,\qquad M=\|\Pi\|,\qquad
                     B_E=L_E^1+L_E^2,\qquad \ell(E)=|E|/s^3 .
$$
$L_E$ 是 $E$ 上的实际时间除以 $s^3 b_s$。选集时可以已知 $q,U,P$。**两条臂的终窗仍为整盒**。

## 结论

对足够大的奇数 $k$，
$$
 \boxed{\qquad
     \int L_E^k\,d\mu+\int B_E^k\,d\Pi
                     \le C_k\ell(E)(M+A_E).
       \qquad}                                                      \tag{1}
$$
特别地对 $1\le p\le k$，
$$
          \int B_E^p\,d\Pi\le
                 C_k M^{1-p/k}\big[\ell(E)(M+A_E)\big]^{p/k}.
                                                                    \tag{2}
$$
可在每次应用前选 $k$，仍按[有效尺度的次序](../frame/baseline.md#如何取有效尺度极限)。

## 只改动三处求和

在[两臂高矩](tandem.md#两个低阶量)的证明中，将付低阶的总价换为
$$
             Z_E=M+A_E+\int B_E^2\,d\Pi .
$$
该文 (2) 中所有双荷 $Q_{y_\nu}$ 在 $E$ 中积分，每根普通窗仍取 $F$。双荷的两根腿都接普通窗时直接按原来的整盒价。接上弱腿时，双荷的点正成为实际时间切口，只需 $A_E,\int B_E\,d\Pi,\int L_E^1 L_E^2\,d\Pi$。因此低阶价为 $C Z_E$。

在[同时交换](tandem.md#同时交换两根弱腿)的每一层，子胞记作 $B$，边长 $d$，令 $L=s/d$。真标记都在 $E\cap B$ 中取，辅助普通窗 $Y$ 仍是完整子胞的窗。先固定余表所需的至多四处正号中心。第一表对其余位置求和用[同号树](roots.md#先将全部固定点合为一顶点)，与[薄层折扣](tandem.md#一层不能承载正量时间)一样，保留最重的至多 $\lceil k/2\rceil$ 条树边即可。在没有固定点的分支取一个根，根仍限于 $E\cap B$。至少有一个这样的根，故在此前的分离项上多付因子
$$
                   C\min(1,L^3\ell(E)).
$$
在余表最后求和时，一枚普通真腿的位置可以放宽到 $D$；**两枚同号真腿的位置只放宽到 $E$**。于是上述 $Z_E$ 适用，没有引入 $A_{D\setminus E}$。

最后在时间分格中改成 $L_{E\cap B}$，顶档到本层允许放大 $L$。本层各胞的分离项合计上界为 $C_{k,J} L^{37-k(3-\rho)}\ell(E) Z_E$，取 $k(3-\rho)>39$ 即可求和。底档的界为
$$
          C_{k,J}(s^3 b_s)^{1-k}
                       \left(A_E+\int B_E\,d\Pi\right).
$$
对 $E\ne\varnothing$ 用 $\ell(E)\ge s^{-3}$，乘上传回费用也至多 $C_{k,J}\ell(E)Z_E$。得到 (1) 的右边先写 $Z_E$ 的版本。用 $t^2\le\epsilon t^k+C_\epsilon$，固定 $k,J$ 后取 $\epsilon$ 足够小即吸收最后一项。其余阶数由 Hölder 得证。

### 另一个单位

若 $M>0$，给定 $\ell(D)$ 的固定上界，(1) 直接给出
$$
     A_E/M\longrightarrow\infty
        \quad\Longrightarrow\quad
          \int B_E^2\,d\Pi=o(A_E).
$$
这里被测集合可以随格距改变，也可只在 $A_E\ll A_D$ 的区域使用。对直连桥没有插值到零阶。
